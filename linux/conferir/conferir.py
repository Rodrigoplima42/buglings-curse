"""Roda os comandos da apostila de Linux, cada seção em uma máquina de treino só dela, e compara com a saída escrita embaixo.

Quem o chama é o conferir.py da raiz: conferir.py linux [capítulos] [--mostra]. Precisa do Linux, com o unshare e as faixas de números do /etc/subuid.

A máquina é uma cópia da do pinguinlings (maquina/): um espaço isolado, em memória, que do computador só enxerga o /usr, sem poder mudá-lo. Por
isso um exemplo pode apagar, criar usuários e usar o root à vontade. O sudo, o su, o systemctl, o journalctl, o dnf, o apt e o ssh de lá são
versões do curso; o resto são os programas do computador, com as mensagens em português.

Um bloco que começa com "$ " é uma conversa com o terminal:
    $ pwd                 um comando. Com "# " no lugar do "$ ", quem o digita é o root, depois de um sudo -i
    /home/aluno           a saída dele, inteira. Sem nada embaixo, ele não pode mostrar nada
    ...                   sozinho, no lugar de linhas que a página não mostra. No fim de uma linha, vale o que vem antes dele
    Senha:                uma pergunta. A conferência responde com a senha
As datas nunca são comparadas, nem a quantidade de espaços. O que cada seção já encontra pronto vem de preparos.sh. Lá, VARIA=1 diz que os
números daquela seção mudam a cada vez, como os dos processos. Um bloco sem o "$ " não é rodado, e aparece no fim.
"""

import os
import re
import select
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

AQUI = Path(__file__).resolve().parent
NOVOS = ["--mount", "--pid", "--net", "--uts", "--ipc"]
TROCA = re.compile(r"(?:sudo -i|su|ssh|exit)\b")
DATA = re.compile(r"\b[A-Za-z]{3}\s+\d+\s+(?:\d\d:\d\d(?::\d\d)?|\d{4})\b")
PERGUNTA = re.compile(r"(?:\[sudo\] senha para \w+|Senha|\S+'s password):$")
SENHA = {"Senha": "maria", "aluno@padaria's password": "sonho"}


def codigos(arquivo):
    """Pares (seção, linhas do bloco)."""
    secao, bloco = "", []
    for linha in [*arquivo.read_text(encoding="utf-8").splitlines(), "fim"]:
        if linha.startswith("    ") or (not linha.strip() and bloco):
            bloco.append(linha[4:])
            continue
        if bloco:
            while not bloco[-1].strip():
                bloco.pop()
            yield secao, bloco
            bloco = []
        if linha.startswith("## "):
            secao = linha.split()[1]


def comandos(bloco):
    """[comando, linhas da saída]"""
    lista = []
    for linha in bloco:
        if linha.startswith(("$ ", "# ")):
            lista.append([linha[2:], []])
        elif lista[-1][0].endswith("\\"):
            lista[-1][0] += "\n" + linha
        else:
            lista[-1][1].append(linha)
    for c in lista:
        while c[1] and not c[1][-1].strip():
            c[1].pop()
    return lista


def rodar(pasta, secao, lista):
    """{número do comando: linhas que ele mostrou}"""
    pasta.mkdir()
    (pasta / "raiz").mkdir()
    funcao = "s_" + secao.replace("+", "x")
    textos = (AQUI / "preparos.sh").read_text(encoding="utf-8")
    (pasta / "preparo").write_text(f"{textos}\ncomum\nif declare -F {funcao} > /dev/null; then {funcao}; fi\n", encoding="utf-8")
    (pasta / "nada").write_text("")
    lib = AQUI / "maquina"
    ligar = ["unshare", "--user", "--map-root-user", "--map-auto", *NOVOS, "--fork", "--kill-child", "bash", lib / "ligar.sh", lib, pasta / "preparo", pasta / "nada", pasta / "raiz"]
    maquina = subprocess.Popen(ligar, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE, start_new_session=True)
    try:
        resposta = maquina.stdout.readline().decode().strip()
        if resposta != "PRONTA":
            maquina.kill()
            sys.exit(f"seção {secao}: a máquina de treino não ligou: {resposta} {maquina.stderr.read().decode()}")
        pid = Path(f"/proc/{maquina.pid}/task/{maquina.pid}/children").read_text().split()[0]
        casa = {"LANG": "pt_BR.UTF-8", "TERM": "dumb", "HOME": "/home/aluno", "USER": "aluno", "LOGNAME": "aluno", "SHELL": "/bin/bash", "TZ": "UTC", "PATH": "/usr/local/bin:/usr/bin:/usr/local/sbin:/usr/sbin", "TIME_STYLE": "+%b %e %H:%M", "COLUMNS": "200"}
        entrar = ["nsenter", "--preserve-credentials", "--user", *NOVOS, "--target", pid, "--", "env", "-i", *(f"{k}={v}" for k, v in casa.items())]
        entrar += ["setpriv", "--reuid", "aluno", "--regid", "aluno", "--init-groups", "env", "--chdir=/home/aluno", "bash", "--noediting", "--login", "-i", "-s"]
        bash = subprocess.Popen(entrar, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, start_new_session=True)
        conversa = Conversa(bash)
        conversa.diz("PS1= PS2=")
        conversa.ate_a_marca()
        saidas = {}
        for n, (comando, saida) in enumerate(lista):
            conversa.diz(comando)
            if TROCA.match(comando):  # quem lê a linha seguinte é outro programa: é preciso esperar que ele comece
                time.sleep(0.8)
                for senha in (SENHA[m[0][:-1]] for l in saida if (m := PERGUNTA.match(l)) and m[0][:-1] in SENHA):
                    conversa.diz(senha)
                    time.sleep(0.8)
            if (mostrado := conversa.ate_a_marca()) is None:
                break
            for _ in range(5):  # o ps pode tirar a foto antes de o grep do outro lado do cano começar. Aí ele é rodado de novo
                if not re.match(r"ps\b.*\| grep", comando) or any("grep" in l for l in mostrado.splitlines()):
                    break
                conversa.diz(comando)
                mostrado = conversa.ate_a_marca() or ""
            saidas[n] = mostrado.splitlines()
            if re.match(r"(?:sudo )?p?kill\b", comando):  # o processo leva um instante para acabar, menos do que alguém leva para digitar
                time.sleep(0.5)
        return saidas
    finally:
        maquina.kill()
        maquina.wait()


class Conversa:
    """Um bash com um comando de cada vez, para um sudo -i ou um su receber o que vem depois dele."""

    def __init__(self, bash):
        self.bash, self.quantas = bash, 0

    def diz(self, linha):
        try:
            self.bash.stdin.write((linha + "\n").encode())
            self.bash.stdin.flush()
        except BrokenPipeError:
            pass

    def ate_a_marca(self):
        """O que saiu desde a última vez, ou None se o bash acabou ou não respondeu."""
        self.quantas += 1
        self.diz(f"printf '\\001{self.quantas}\\002\\n'")
        marca, lido, fim = f"\x01{self.quantas}\x02\n".encode(), b"", time.monotonic() + 20
        while marca not in lido:
            pronto, _, _ = select.select([self.bash.stdout], [], [], max(0, fim - time.monotonic()))
            pedaco = os.read(self.bash.stdout.fileno(), 65536) if pronto else b""
            if not pedaco:
                return None
            lido += pedaco
        return lido.partition(marca)[0].decode(errors="replace")


def limpar(linha, varia):
    linha = re.sub(r"^(-?bash): linha \d+: ", "bash: ", linha)
    linha = re.sub(r"^([-dlcbps][-rwxsStT]{9})[.+]", r"\1", linha)  # o ponto do SELinux, que só há em algumas distribuições
    linha = DATA.sub("DATA", linha)
    if "/usr/" in linha:  # o root do computador não existe dentro da máquina, e o que é dele aparece como de ninguém
        linha = linha.replace("nobody nobody", "root root")
    if varia:
        linha = re.sub(r"\d+", "9", linha)
        linha = re.sub(r"( \? +[RS])N", r"\1", linha)  # o N é de quando a própria conferência roda com a prioridade baixa
        linha = re.sub(r"( \? +)R ", r"\1S ", linha)  # no ps, um processo pode estar rodando ou esperando naquele instante
    return " ".join(linha.split())


def bate(escrito, obtido):
    if not escrito:
        return not obtido
    if escrito[0] == "...":
        return any(bate(escrito[1:], obtido[i:]) for i in range(len(obtido) + 1))
    if not obtido:
        return False
    certa = obtido[0].startswith(escrito[0][:-3].rstrip()) if escrito[0].endswith("...") else escrito[0] == obtido[0]
    return certa and bate(escrito[1:], obtido[1:])


def conferir(pasta, secao, blocos, varia):
    lista = [c for b in blocos if b[0].startswith("$ ") for c in comandos(b)]
    soltos = [b for b in blocos if not b[0].startswith("$ ")]
    if not lista:
        return 0, [], soltos, []
    saidas = rodar(pasta / secao.replace("+", "x"), secao, lista)
    problemas, visto = [], []
    for n, (comando, saida) in enumerate(lista):
        if n not in saidas:
            problemas.append(f"{comando}\n      a conversa parou aqui")
            break
        visto.append((comando, saidas[n]))
        escrito = [limpar(l, varia) for l in saida if not PERGUNTA.match(l)]
        obtido = [limpar(l, varia) for l in saidas[n]]
        if re.match(r"(?:sudo )?ls\b(?!.*[|])(?!.*[^2]>)(?!.* -\w*l)", comando):  # em um terminal, o ls usa colunas
            escrito, obtido = ([" ".join(x)] if x else [] for x in (escrito, obtido))
        if re.match(r"(?:sudo )?(?:find|grep -r|tar -t)", comando) and "..." not in escrito:  # a ordem em que eles visitam as pastas não é certa
            escrito, obtido = sorted(escrito), sorted(obtido)
        if not bate(escrito, obtido):
            problemas.append(f"{comando}\n      escrito: " + "\n               ".join(escrito) + "\n      obtido:  " + "\n               ".join(saidas[n]))
    return len(lista), problemas, soltos, visto


def main():
    capitulos, so = Path(sys.argv[1]), [a for a in sys.argv[2:] if a != "--mostra"]
    secoes = {}
    for arquivo in sorted(capitulos.glob("*.md")):
        if not so or arquivo.name[:2] in so:
            for secao, bloco in codigos(arquivo):
                secoes.setdefault(secao, []).append(bloco)
    variam = set(re.findall(r"^s_(\w+)\(\) \{ VARIA=1", (AQUI / "preparos.sh").read_text(encoding="utf-8"), re.MULTILINE))
    with tempfile.TemporaryDirectory() as t, ThreadPoolExecutor(6) as varios:
        resultados = list(varios.map(lambda s: conferir(Path(t), *s, s[0].replace("+", "x") in variam), secoes.items()))
    if "--mostra" in sys.argv:
        for secao, (*_, visto) in zip(secoes, resultados):
            for comando, saida in visto:
                print(f"[{secao}] $ {comando}", *saida, sep="\n")
    for secao, (_, problemas, _, _) in zip(secoes, resultados):
        for p in problemas:
            print(f"seção {secao}: PROBLEMA: {p}")
    for secao, (_, _, soltos, _) in zip(secoes, resultados):
        for b in soltos:
            print(f"seção {secao}: não rodado: {b[0]}" + (f" (e mais {len(b) - 1})" if len(b) > 1 else ""))
    ruins = sum(len(r[1]) for r in resultados)
    print(f"{len(secoes)} seções, {sum(r[0] for r in resultados)} comandos conferidos, {ruins} problemas")
    sys.exit(1 if ruins else 0)


if __name__ == "__main__":
    main()
