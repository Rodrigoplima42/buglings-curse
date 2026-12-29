"""Roda os exemplos de PHP da apostila, e compara com o resultado escrito depois do //.

Quem o chama é o conferir.py da raiz: conferir.py php [capítulos] [--erros]. Capítulo é um número, como 7, e seção, um s com o número, como s52.
Precisa do PHP 8.3 ou mais novo, com mbstring.

Confere, dentro de cada seção:
    2 + 2                         // 4                 o valor de uma linha sem ponto e vírgula, com ===
    echo "oi";                    // oi                o que apareceu
    $n = 5 * 3;                   // 15                o valor que ficou na variável
    [$a, $b] = [1, 2];            // $a é 1, $b é 2    o de cada uma
    intdiv(1, 0)                  // DivisionByZeroError: Division by zero
    $lista[9]                     // null, com o aviso: Undefined array key 9
    readonly function f() {}      // Parse error       o erro que não deixa o arquivo rodar. Também Fatal error
e a saída inteira, quando ela vem em comentários depois do código. Uma linha que não diz "aviso" não pode dar nenhum.

Os blocos de uma seção usam os nomes uns dos outros. Quando dois têm uma função ou uma classe com o mesmo nome, vale a mais nova.
Um bloco com <?php é um arquivo inteiro. O nome dele vem em um comentário na primeira linha, e um servidor de verdade responde por ele: o bloco
de HTML que vem depois é a resposta, com o pedido em um comentário na primeira linha, como <!-- GET ola.php?nome=Lia -->.
Os outros comentários aparecem no fim, para ninguém achar que foram conferidos.
"""

import http.client
import json
import re
import shutil
import socket
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent.parent / "base"))
import exemplos  # noqa: E402

REGRA = re.compile(r"""(?P<nota>//[^\n]*|\#(?!\[)[^\n]*|/\*[\s\S]*?\*/)|(?P<texto>"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*'|<<<(?P<aspa>['"]?)(?P<fim>[A-Z]+)(?P=aspa)\n[\s\S]*?\n[ ]*(?P=fim)\b)""")
PRENDE = re.compile(r"^(?:(?:abstract|final|readonly)\s+)*(?:function\s+&?\w|class\s|interface\s|trait\s|enum\s|if\b|for\b|foreach\b|while\b|do\b|switch\b|try\b|namespace\b|use\s|declare\b|const\s|return\b|unset\b|echo\b|print\b|#\[)")
DECLARA = re.compile(r"^(?:#\[[^\]]*\]\s*)?(?:(?:abstract|final|readonly)\s+)*(?:function|class|interface|trait|enum)\s+(\w+)")


def resultado(c, linhas):
    """A nota de baixo é o resultado deste comando, e não a saída do bloco?"""
    return bool(re.match(r"(?:Fatal|Parse) error", c.depois[0])) or (linhas == 1 and not PRENDE.match(c.codigo) and not c.codigo.endswith(";"))


def arquivo_inteiro(texto):
    return "<?php" in texto or "<?=" in texto


def outra_lingua(texto):
    return bool(re.match(r"\s*(?:<[a-zA-Z!]|php -|\{|\[$|HTTP/)", texto)) or bool(re.search(r"\bawait \w|^const \w+ = await", texto, re.MULTILINE))


def rodar(anteriores, bloco):
    """(certos, problemas, soltos) de um bloco. Um erro fatal derruba o PHP: o conferidor recomeça sem aquele comando."""
    declarados = {m[1] for c in bloco.comandos if (m := DECLARA.match(c.codigo))}
    pecas = []
    for b in reversed(anteriores):
        do_bloco = []
        for c in b.comandos:
            m = DECLARA.match(c.codigo)
            if (m and m[1] in declarados) or re.search(r"\b(?:Fatal|Parse) error", c.nota):
                continue
            do_bloco.append((c, False))
        declarados |= {m[1] for c in b.comandos if (m := DECLARA.match(c.codigo))}
        estrito = any(c.codigo.startswith("declare(strict") for c in b.comandos)
        pecas = [(c, v, estrito, b) for c, v in do_bloco] + pecas
    estrito = any(c.codigo.startswith("declare(strict") for c in bloco.comandos)
    pecas += [(c, True, estrito, bloco) for c in bloco.comandos]
    dados = []
    for c, vale, e, b in pecas:
        espaco = "".join(x.codigo + "\n" for x in b.comandos if re.match(r"namespace \w[\w\\]*;$|use [^(]*;$", x.codigo) and x.linha < c.linha)
        dados.append(
            dict(
                codigo=c.codigo,
                antes=("declare(strict_types=1);\n" if e else "") + espaco,
                expressao=not PRENDE.match(c.codigo) and not c.codigo.endswith(";"),
                nota=c.nota,
                depois=c.depois,
                vale=vale,
                pula=c.codigo.startswith("declare(strict") or bool(re.match(r"namespace \w[\w\\]*;$|use [^(]*;$", c.codigo)),
            )
        )
    certos, problemas, soltos = 0, [], [n for c in bloco.comandos for n in c.dentro]
    fatais = {}
    with tempfile.TemporaryDirectory() as pasta:
        for _ in range(12):
            ficha, volta = Path(pasta) / ".pecas.json", Path(pasta) / ".volta.json"
            ficha.write_text(json.dumps(dados))
            volta.unlink(missing_ok=True)
            try:  # quem lê o teclado recebe estas duas linhas
                r = subprocess.run(["php", "-d", "display_errors=0", "-d", "log_errors=0", "-d", "zend.assertions=1", AQUI / "rodar.php", ficha, volta], cwd=pasta, input="Ana\n20\n", capture_output=True, text=True, timeout=10)
            except subprocess.TimeoutExpired:
                return 0, [f"o bloco {bloco.numero} não acabou em 10 segundos"], []
            if not volta.exists():
                return 0, [f"o PHP parou: {r.stdout[-300:]} {r.stderr[-300:]}"], []
            resposta = json.loads(volta.read_text())
            if resposta["fatal"] is None:
                break
            i, mensagem = resposta["fatal"]
            fatais[i] = mensagem
            dados[i]["pula"] = True
    for i, mensagem in fatais.items():
        nota = dados[i]["nota"]
        m = re.match(r"(Parse|Fatal) error(?:: (.*))?$", nota)
        if m and (not m[2] or m[2].rstrip(".") in mensagem):
            certos += 1
        elif dados[i]["vale"]:
            problemas.append(f"{dados[i]['codigo']}\n      escrito: {nota}\n      erro fatal: {mensagem}")
    return certos + resposta["certos"], problemas + resposta["problemas"], soltos + resposta["soltos"]


def porta_livre():
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def enxuto(t):
    return "\n".join(l.strip() for l in t.strip().split("\n") if l.strip())


def paginas(blocos):
    """Os arquivos inteiros de uma seção, servidos pelo servidor embutido do PHP."""
    certos, problemas, soltos = 0, [], []
    with tempfile.TemporaryDirectory() as pasta:
        porta = porta_livre()
        servidor = None
        biscoito = ""
        try:
            for b in blocos:
                if arquivo_inteiro(b.texto):
                    m = re.search(r"(?://|<!--) (\S+\.php)", b.texto.split("\n")[0]) or re.search(r"^// (\S+\.php)", b.texto, re.MULTILINE)
                    nome = Path(pasta) / (m[1] if m else "pagina.php")
                    nome.parent.mkdir(parents=True, exist_ok=True)
                    nome.write_text(b.texto)
                    r = subprocess.run(["php", "-l", nome], capture_output=True, text=True)
                    if r.returncode:
                        problemas.append((b.secao, r.stdout + r.stderr))
                    continue
                m = re.match(r"<!-- (GET|POST) (\S+?)(?:, com (.*?))? -->\n", b.texto)
                js = "await fetch(" in b.texto
                if not m and not js:
                    continue
                if not servidor:
                    servidor = subprocess.Popen(["php", "-d", "display_errors=1", "-d", f"session.save_path={pasta}", "-S", f"127.0.0.1:{porta}", "-t", pasta], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                    for _ in range(100):
                        try:
                            socket.create_connection(("127.0.0.1", porta), 0.2).close()
                            break
                        except OSError:
                            time.sleep(0.03)
                if js:  # o node faz o papel do navegador
                    contas = re.findall(r"^(\w[^\n;]*?)\s+// (.+)$", b.texto, re.MULTILINE)
                    programa = b.texto.replace('fetch("/', f'fetch("http://127.0.0.1:{porta}/') + "".join(f"\nconsole.log(JSON.stringify({e}));" for e, _ in contas)
                    r = subprocess.run(["node", "--input-type=module", "-e", programa], capture_output=True, text=True, timeout=20)
                    if r.stdout.split() == [v.replace(" ", "") for _, v in contas] and contas:
                        certos += len(contas)
                    else:
                        problemas.append((b.secao, f"o JavaScript deu {r.stdout} {r.stderr[-400:]}"))
                    continue
                c = http.client.HTTPConnection("127.0.0.1", porta, timeout=10)
                cabecas = {"Cookie": biscoito} if biscoito else {}
                if m[1] == "POST":
                    cabecas["Content-Type"] = "application/x-www-form-urlencoded"
                c.request(m[1], "/" + m[2], m[3] or "", cabecas)
                r = c.getresponse()
                corpo = r.read().decode()
                biscoito = (r.getheader("Set-Cookie") or biscoito).split(";")[0]
                if enxuto(corpo) == enxuto(b.texto[m.end() :]):
                    certos += 1
                else:
                    problemas.append((b.secao, f"{m[1]} {m[2]}\n      escrito: {enxuto(b.texto[m.end():])}\n      obtido:  {enxuto(corpo)}"))
        finally:
            if servidor:
                servidor.terminate()
                servidor.wait()
    return certos, problemas, soltos


def main():
    pasta, escolhidos, so_erros = exemplos.argumentos()
    if not shutil.which("php"):
        sys.exit("Precisa do PHP 8.3 ou mais novo.")
    todos = exemplos.blocos(pasta, escolhidos, REGRA, lambda t: not arquivo_inteiro(t) and not outra_lingua(t), resultado)
    secoes = {}
    for b in todos:
        for i in range(len(b.comandos) - 1, 0, -1):  # um echo sem ponto e vírgula continua na linha de baixo
            a, c = b.comandos[i - 1 : i + 1]
            if a.codigo.startswith("echo ") and not a.codigo.endswith(";"):
                b.comandos[i - 1 : i + 1] = [exemplos.Comando(f"{a.codigo}\n{c.codigo}", f"{a.limpo}\n{c.limpo}", c.nota, a.dentro + [a.nota] * bool(a.nota) + c.dentro, c.depois, a.linha)]
        secoes.setdefault(b.secao, []).append(b)
    certos, problemas, soltos = 0, [], []
    with ThreadPoolExecutor(8) as grupo:
        tarefas = [(b, grupo.submit(rodar, [a for a in secoes[b.secao][:i] if a.comandos], b)) for bs in secoes.values() for i, b in enumerate(bs) if b.comandos]
        folhas = [grupo.submit(paginas, bs) for bs in secoes.values() if any(arquivo_inteiro(b.texto) for b in bs)]
        for b, t in tarefas:
            c, p, s = t.result()
            certos += c
            problemas += [(b.secao, x) for x in p]
            soltos += [(b.secao, x) for x in s]
        for t in folhas:
            c, p, s = t.result()
            certos, problemas, soltos = certos + c, problemas + p, soltos + s
    return exemplos.relatorio(len(todos), certos, problemas, soltos, so_erros)


if __name__ == "__main__":
    sys.exit(main())
