"""Os programas da máquina de treino que não dá para usar do computador: sudo, su e passwd, refeitos para
funcionar aqui dentro, e versões pequenas de systemctl, journalctl, dnf, apt e ssh.

Roda sempre como root. O primeiro argumento é o número de quem chamou; o segundo, o nome do programa."""

import ctypes
import getpass
import grp
import hashlib
import os
import pwd
import re
import shlex
import shutil
import signal
import subprocess
import sys
import time
from pathlib import Path

CAMINHO = "/usr/local/bin:/usr/bin:/usr/local/sbin:/usr/sbin"
UNIDADES = Path("/etc/systemd/system")
LIGADOS = UNIDADES / "multi-user.target.wants"
ESTADO = Path("/run/servicos")
DIARIO = Path("/var/log/servicos")
PACOTES = Path("/var/lib/treino/pacotes")


def sair(texto, codigo=1):
    print(texto, file=sys.stderr)
    sys.exit(codigo)


def anotar(arquivo, texto):
    Path(arquivo).parent.mkdir(parents=True, exist_ok=True)
    with open(arquivo, "a", encoding="utf-8") as saida:
        saida.write(texto + "\n")


# --- senhas

def embaralhar(senha, sal):
    return f"$treino${sal}${hashlib.sha256((sal + senha).encode()).hexdigest()}"


def definir_senha(nome, senha):
    arquivo = Path("/etc/shadow")
    linhas = []
    for linha in arquivo.read_text().splitlines():
        campos = linha.split(":")
        if campos[0] == nome:
            campos[1] = embaralhar(senha, os.urandom(4).hex())
        linhas.append(":".join(campos))
    arquivo.write_text("\n".join(linhas) + "\n")


def guardada(nome):
    for linha in Path("/etc/shadow").read_text().splitlines():
        campos = linha.split(":")
        if campos[0] == nome:
            return campos[1]
    return "!"


def senha_certa(nome, senha):
    guardado = guardada(nome)
    partes = guardado.split("$")
    return len(partes) == 4 and partes[1] == "treino" and embaralhar(senha, partes[2]) == guardado


def perguntar(texto):
    """Pergunta no terminal, mesmo que a entrada seja um |. Sem terminal, como no validar, lê da entrada
    uma letra por vez, para não comer o que vem depois."""
    if ha_terminal():
        try:
            return getpass.getpass(texto)
        except EOFError:
            print()
            return ""
    return ler_linha()


def ha_terminal():
    try:
        os.close(os.open("/dev/tty", os.O_RDWR | os.O_NOCTTY))
        return True
    except OSError:
        return False


def ler_linha():
    lido = b""
    while (letra := os.read(0, 1)) not in (b"", b"\n"):
        lido += letra
    return lido.decode(errors="replace")


# --- virar outra pessoa

def virar(pessoa):
    os.initgroups(pessoa.pw_name, pessoa.pw_gid)
    os.setresgid(pessoa.pw_gid, pessoa.pw_gid, pessoa.pw_gid)
    os.setresuid(pessoa.pw_uid, pessoa.pw_uid, pessoa.pw_uid)


def ambiente_novo(pessoa):
    mantidos = {n: os.environ[n] for n in ("TERM", "LANG", "LC_ALL", "COLORTERM", "TREINO") if n in os.environ}
    return {**mantidos, "HOME": pessoa.pw_dir, "USER": pessoa.pw_name, "LOGNAME": pessoa.pw_name,
            "SHELL": pessoa.pw_shell, "PATH": CAMINHO}


def executar(comando, ambiente):
    try:
        os.execvpe(comando[0], comando, ambiente)
    except FileNotFoundError:
        sair(f"{comando[0]}: comando não encontrado", 127)
    except PermissionError:
        sair(f"{comando[0]}: permissão negada", 126)


def abrir_shell(pessoa, ambiente, login, comando=None):
    if login:
        try:
            os.chdir(pessoa.pw_dir)
        except OSError:
            os.chdir("/")
    if "nologin" in pessoa.pw_shell:
        sair("Esta conta não pode abrir um terminal.")
    extra = ["-c", comando] if comando else []
    if not comando and not sys.stdin.isatty():
        extra = ["-s"]
    os.execve("/bin/bash", ["-bash" if login else "bash", *extra], ambiente)


def achar(nome, programa):
    try:
        return pwd.getpwnam(nome)
    except KeyError:
        sair(f"{programa}: o usuário {nome} não existe")


def permitido_no_sudo(quem):
    grupos = {g.gr_name for g in grp.getgrall() if quem.pw_name in g.gr_mem}
    grupos.add(grp.getgrgid(quem.pw_gid).gr_name)
    regras = [Path("/etc/sudoers"), *sorted(Path("/etc/sudoers.d").glob("*"))]
    for arquivo in regras:
        for linha in arquivo.read_text(encoding="utf-8").splitlines():
            partes = linha.split("#")[0].split()
            if len(partes) < 2:
                continue
            alvo = partes[0]
            if alvo == quem.pw_name or alvo == "ALL" or (alvo.startswith("%") and alvo[1:] in grupos):
                return True
    return False


def sudo(quem, argumentos):
    uso = "Uso: sudo <comando>, sudo -i (abre um terminal do root) ou sudo -u <usuário> <comando>"
    alvo, login, shell, listar = "root", False, False, False
    while argumentos and argumentos[0].startswith("-"):
        opcao = argumentos.pop(0)
        if opcao in ("-i", "--login"):
            login = True
        elif opcao in ("-s", "--shell"):
            shell = True
        elif opcao in ("-u", "--user") and argumentos:
            alvo = argumentos.pop(0)
        elif opcao in ("-l", "--list"):
            listar = True
        elif opcao in ("-k", "-K"):
            Path(f"/run/sudo/{quem.pw_uid}").unlink(missing_ok=True)
            return
        elif opcao == "--":
            break
        else:
            sair(f"sudo: este treino não conhece a opção {opcao}\n{uso}")
    if not (argumentos or login or shell or listar):
        sair(uso)
    pessoa = achar(alvo, "sudo")
    if quem.pw_uid != 0:
        marca = Path(f"/run/sudo/{quem.pw_uid}")
        if not (marca.exists() and time.time() - marca.stat().st_mtime < 300):
            for tentativa in range(3):
                senha = perguntar(f"[sudo] senha para {quem.pw_name}: ")
                if senha_certa(quem.pw_name, senha):
                    break
                if not senha and not ha_terminal():
                    sair("sudo: nenhuma senha foi informada")
                if tentativa < 2:
                    print("Sinto muito, tente novamente.", file=sys.stderr)
            else:
                sair("sudo: 3 tentativas de senha incorretas")
        if not permitido_no_sudo(quem):
            anotar("/var/log/sudo.log", f"{quem.pw_name} : NEGADO ; COMMAND={shlex.join(argumentos)}")
            sair(f"{quem.pw_name} não está no arquivo sudoers.")
        marca.parent.mkdir(exist_ok=True)
        marca.touch()
    if listar:
        print(f"O usuário {quem.pw_name} pode executar qualquer comando, como qualquer usuário, em treino.")
        return
    anotar("/var/log/sudo.log", f"{quem.pw_name} : USER={alvo} ; COMMAND={shlex.join(argumentos) or 'bash'}")
    ambiente = {**ambiente_novo(pessoa), "SUDO_USER": quem.pw_name, "SUDO_UID": str(quem.pw_uid)}
    virar(pessoa)
    if login or shell:
        abrir_shell(pessoa, ambiente, login, shlex.join(argumentos) if argumentos else None)
    executar(argumentos, ambiente)


def su(quem, argumentos):
    login, comando, nome = False, None, "root"
    while argumentos:
        item = argumentos.pop(0)
        if item in ("-", "-l", "--login"):
            login = True
        elif item in ("-c", "--command") and argumentos:
            comando = argumentos.pop(0)
        elif item.startswith("-"):
            sair(f"su: este treino não conhece a opção {item}\nUso: su - <usuário>")
        else:
            nome = item
    pessoa = achar(nome, "su")
    if quem.pw_uid != 0 and not senha_certa(nome, perguntar("Senha: ")):
        sair("su: Falha de autenticação")
    anotar("/var/log/su.log", f"{quem.pw_name} -> {nome}")
    ambiente = ambiente_novo(pessoa) if login else {**os.environ, "HOME": pessoa.pw_dir, "USER": nome, "LOGNAME": nome}
    virar(pessoa)
    abrir_shell(pessoa, ambiente, login, comando)


def passwd(quem, argumentos):
    nome = argumentos[0] if argumentos else quem.pw_name
    if nome.startswith("-"):
        sair(f"passwd: este treino não conhece a opção {nome}\nUso: passwd [usuário]")
    if quem.pw_uid != 0 and nome != quem.pw_name:
        sair("passwd: Somente o root pode mudar a senha de outra pessoa.")
    achar(nome, "passwd")
    print(f"Mudando a senha de {nome}.", flush=True)
    if quem.pw_uid != 0 and not senha_certa(nome, perguntar("Senha atual: ")):
        sair("passwd: Senha atual incorreta. Nada mudou.")
    nova = perguntar("Nova senha: ")
    if not nova:
        sair("passwd: A senha não pode ficar vazia. Nada mudou.")
    if perguntar("Digite a nova senha de novo: ") != nova:
        sair("passwd: As duas não são iguais. Nada mudou.")
    definir_senha(nome, nova)
    print("passwd: senha atualizada com sucesso")


# --- responder

def responder(quem, argumentos):
    if not argumentos:
        sair("Uso: responder <resposta>")
    anotar("/run/resposta", " ".join(argumentos))
    print("Resposta anotada. Veja na tela do pinguinlings se está certa.")


# --- serviços

def exigir_root(quem, programa, o_que):
    if quem.pw_uid != 0:
        sair(f"{programa}: {o_que} precisa do root: permissão negada. Use o sudo.")


def nome_do_servico(texto):
    return texto.removesuffix(".service")


def unidade(nome):
    arquivo = UNIDADES / f"{nome}.service"
    if not arquivo.exists():
        sair(f"Unit {nome}.service could not be found. (não existe um serviço com esse nome)", 4)
    dados = {}
    for linha in arquivo.read_text(encoding="utf-8").splitlines():
        if "=" in linha and not linha.lstrip().startswith("#"):
            chave, _, valor = linha.partition("=")
            dados[chave.strip()] = valor.strip()
    return dados


def pid_de(nome):
    try:
        pid = int((ESTADO / f"{nome}.pid").read_text())
        estado = Path(f"/proc/{pid}/stat").read_text().rpartition(")")[2].split()[0]
        return pid if estado != "Z" else None
    except (OSError, ValueError):
        return None


def situacao(nome):
    if pid_de(nome):
        return "active"
    return "failed" if (ESTADO / f"{nome}.pid").exists() else "inactive"


def registrar(nome, quem, texto):
    anotar(DIARIO / f"{nome}.log", f"{time.strftime('%b %d %H:%M:%S')} treino {quem}: {texto}")


# Faz o papel do systemd para um serviço: junta o que ele escreve no diário.
def iniciar(nome):
    if pid_de(nome):
        return True
    dados = unidade(nome)
    comando = shlex.split(dados.get("ExecStart", ""))
    ESTADO.mkdir(exist_ok=True)
    registrar(nome, "systemd", f"Starting {nome}.service - {dados.get('Description', nome)}...")
    (ESTADO / f"{nome}.pid").write_text("0")
    try:
        pessoa = pwd.getpwnam(dados.get("User", "root"))
    except KeyError:
        registrar(nome, "systemd", f"{nome}.service: Failed to determine user credentials: o usuário {dados['User']} não existe")
        registrar(nome, "systemd", f"{nome}.service: Failed with result 'exit-code'.")
        return False
    leitura, escrita = os.pipe()
    if (vigia := os.fork()) == 0:
        # O vigia fica vivo enquanto o serviço estiver, e escreve no diário.
        os.close(leitura)
        os.setsid()
        nulo = os.open("/dev/null", os.O_RDWR)
        for canal in (0, 1, 2):
            os.dup2(nulo, canal)
        try:
            processo = subprocess.Popen(
                comando, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
                errors="replace", cwd="/", preexec_fn=lambda: virar(pessoa),
                env={"PATH": CAMINHO, "LC_ALL": "C.UTF-8", "HOME": pessoa.pw_dir, "PYTHONUNBUFFERED": "1"})
        except OSError as erro:
            registrar(nome, "systemd", f"{nome}.service: Failed to execute {comando[0] if comando else ''}: {os.strerror(erro.errno)}")
            registrar(nome, "systemd", f"{nome}.service: Failed with result 'exit-code'.")
            os._exit(1)
        (ESTADO / f"{nome}.pid").write_text(str(processo.pid))
        os.write(escrita, b"1")
        for linha in processo.stdout:
            registrar(nome, f"{nome}[{processo.pid}]", linha.rstrip())
        codigo = processo.wait()
        if not (ESTADO / f"{nome}.parando").exists() and codigo != 0:
            registrar(nome, "systemd", f"{nome}.service: Main process exited, code=exited, status={codigo}")
            registrar(nome, "systemd", f"{nome}.service: Failed with result 'exit-code'.")
        os._exit(0)
    os.close(escrita)
    os.read(leitura, 1)
    for _ in range(12):  # um serviço mal configurado costuma cair logo no começo
        time.sleep(0.05)
        if not pid_de(nome):
            time.sleep(0.1)
            return False
    registrar(nome, "systemd", f"Started {nome}.service - {dados.get('Description', nome)}.")
    return True


def parar(nome):
    if pid := pid_de(nome):
        parando = ESTADO / f"{nome}.parando"
        parando.touch()
        os.kill(pid, signal.SIGTERM)
        for _ in range(40):
            if not pid_de(nome):
                break
            time.sleep(0.05)
        else:
            os.kill(pid, signal.SIGKILL)
        time.sleep(0.1)
        parando.unlink()
        registrar(nome, "systemd", f"Stopped {nome}.service.")
    (ESTADO / f"{nome}.pid").unlink(missing_ok=True)


def systemctl(quem, argumentos):
    opcoes = [a for a in argumentos if a.startswith("-")]
    resto = [a for a in argumentos if not a.startswith("-")]
    for opcao in opcoes:
        if opcao not in ("--now", "--no-pager", "--quiet", "-q", "-l", "--all", "-a", "--type=service", "--failed"):
            sair(f"systemctl: este treino não conhece a opção {opcao}")
    acao, nomes = (resto[0], [nome_do_servico(n) for n in resto[1:]]) if resto else ("list-units", [])
    if acao == "list-units":
        todos = sorted(a.stem for a in UNIDADES.glob("*.service"))
        if "--failed" in opcoes:
            todos = [n for n in todos if situacao(n) == "failed"]
        print(f"  {'UNIT':<24}{'ACTIVE':<10}DESCRIPTION")
        for nome in todos:
            print(f"{'●' if situacao(nome) == 'failed' else ' '} {nome + '.service':<24}{situacao(nome):<10}{unidade(nome).get('Description', '')}")
        return
    if acao == "daemon-reload":
        exigir_root(quem, "systemctl", "recarregar os serviços")
        return
    conhecidas = ("start", "stop", "restart", "enable", "disable", "status", "is-active", "is-enabled", "cat")
    if acao not in conhecidas:
        sair(f"systemctl: este treino só conhece: {', '.join(conhecidas)}, daemon-reload e list-units")
    if not nomes:
        sair(f"systemctl: diga qual serviço: systemctl {acao} <serviço>")
    codigo = 0
    for nome in nomes:
        unidade(nome)
        ligacao = LIGADOS / f"{nome}.service"
        if acao in ("start", "stop", "restart", "enable", "disable"):
            exigir_root(quem, "systemctl", f"{acao} {nome}")
        if acao in ("stop", "restart") or (acao == "disable" and "--now" in opcoes):
            parar(nome)
        if acao == "enable" and not ligacao.is_symlink():
            LIGADOS.mkdir(exist_ok=True)
            ligacao.symlink_to(UNIDADES / f"{nome}.service")
            print(f"Created symlink '{ligacao}' → '{UNIDADES / (nome + '.service')}'.")
        if acao == "disable" and ligacao.is_symlink():
            ligacao.unlink()
            print(f"Removed '{ligacao}'.")
        if acao in ("start", "restart") or (acao == "enable" and "--now" in opcoes):
            if not iniciar(nome):
                print(f"Job for {nome}.service failed because the control process exited with error code.\n"
                      f'See "systemctl status {nome}.service" and "journalctl -u {nome}.service" for details.', file=sys.stderr)
                codigo = 1
        if acao == "is-active":
            if not {"--quiet", "-q"} & set(opcoes):
                print(situacao(nome))
            codigo = codigo if situacao(nome) == "active" else 3
        if acao == "is-enabled":
            print("enabled" if ligacao.is_symlink() else "disabled")
        if acao == "cat":
            print(f"# {UNIDADES / (nome + '.service')}\n" + (UNIDADES / f"{nome}.service").read_text(), end="")
        if acao == "status":
            estado = situacao(nome)
            texto = {"active": "active (running)", "failed": "failed (Result: exit-code)", "inactive": "inactive (dead)"}[estado]
            print(f"{'●' if estado == 'active' else '×' if estado == 'failed' else '○'} {nome}.service - {unidade(nome).get('Description', '')}")
            print(f"     Loaded: loaded ({UNIDADES / (nome + '.service')}; {'enabled' if ligacao.is_symlink() else 'disabled'})")
            print(f"     Active: {texto}")
            if estado == "active":
                print(f"   Main PID: {pid_de(nome)}")
            diario = DIARIO / f"{nome}.log"
            if diario.exists():
                print("\n" + "\n".join(diario.read_text(encoding="utf-8").splitlines()[-6:]))
            codigo = 0 if estado == "active" else 3
    sys.exit(codigo)


def journalctl(quem, argumentos):
    nomes, quantas, seguir, buscar = [], None, False, None
    while argumentos:
        item = argumentos.pop(0)
        if item in ("-u", "--unit", "-n", "--lines", "-g", "--grep") and argumentos:
            valor = argumentos.pop(0)
            if item in ("-u", "--unit"):
                nomes.append(nome_do_servico(valor))
            elif item in ("-g", "--grep"):
                buscar = valor
            elif valor.isdecimal():
                quantas = int(valor)
            else:
                sair(f"journalctl: {valor} não é um número de linhas")
        elif item.startswith("-u"):
            nomes.append(nome_do_servico(item[2:]))
        elif re.fullmatch(r"-n\d+", item):
            quantas = int(item[2:])
        elif item in ("-f", "--follow"):
            seguir = True
        elif item in ("-e", "-x", "-xe", "-ex", "--no-pager", "-b"):
            pass
        else:
            sair(f"journalctl: este treino não conhece {item}. Use -u <serviço>, -n <linhas>, -g <texto> e -f.")
    if not permitido_no_sudo(quem) and quem.pw_uid != 0:
        sair("journalctl: você não tem permissão para ler o diário.")

    def linhas():
        arquivos = [DIARIO / f"{n}.log" for n in nomes] if nomes else sorted(DIARIO.glob("*.log"))
        todas = [li for a in arquivos if a.exists() for li in a.read_text(encoding="utf-8").splitlines()]
        if len(arquivos) > 1:
            todas.sort(key=lambda li: li[:15])
        return [li for li in todas if buscar is None or re.search(buscar, li, re.I)]

    atuais = linhas()
    if seguir:
        quantas = quantas or 10
    mostradas = atuais[-quantas:] if quantas else atuais
    texto = "\n".join(mostradas) or "-- No entries --"
    if not seguir:
        if sys.stdout.isatty() and len(mostradas) > shutil.get_terminal_size().lines - 2:
            subprocess.run(["less", "-R"], input=texto, text=True)
        else:
            print(texto)
        return
    print(texto, flush=True)
    vistas = len(atuais)
    while True:
        time.sleep(0.3)
        atuais = linhas()
        for linha in atuais[vistas:]:
            print(linha, flush=True)
        vistas = len(atuais)


# --- pacotes

CATALOGO = {
    "cowsay": ("3.8", "Uma vaca que diz o que você mandar", """#!/bin/bash
t="${*:-Muu}"; l=$(printf '%*s' $(( ${#t} + 2 )) '')
echo " ${l// /_}"; echo "< $t >"; echo " ${l// /-}"
cat <<'F'
        \\   ^__^
         \\  (oo)\\_______
            (__)\\       )\\/\\
                ||----w |
                ||     ||
F
"""),
    "fortune": ("1.99", "Mostra uma frase sorteada", """#!/bin/bash
f=("Quem lê a mensagem de erro já resolveu metade." "Um backup que nunca foi testado é só uma esperança." "O root não perdoa erro de digitação.")
echo "${f[RANDOM % ${#f[@]}]}"
"""),
    "cofre": ("2.1", "Guarda senhas", "#!/bin/bash\necho 'Cofre fechado. Nenhuma senha guardada ainda.'\n"),
    "dado": ("1.0", "Joga um dado de seis lados", "#!/bin/bash\necho $(( RANDOM % 6 + 1 ))\n"),
    "barra-de-busca": ("7.2", "Uma barra de buscas que ninguém pediu", "#!/bin/bash\necho 'Instale também os nossos outros 14 programas!'\n"),
}


FALHA = {"cofre": "corrige uma falha que deixava abrir o cofre sem a senha"}
OPCOES_DE_PACOTES = {"-y", "--yes", "--assumeyes", "--installed", "--upgradable", "--upgrades", "--security",
                     "--only-upgrade", "--refresh"}


def versao_de(nome):
    """A versão instalada, ou "" se não estiver. Um arquivo vazio é a versão mais nova."""
    arquivo = PACOTES / nome
    return (arquivo.read_text().strip() or CATALOGO[nome][0]) if arquivo.exists() else ""


def pacotes(quem, argumentos, programa):
    opcoes = {a for a in argumentos if a.startswith("-")}
    if desconhecidas := opcoes - OPCOES_DE_PACOTES:
        sair(f"{programa}: este treino não conhece a opção {min(desconhecidas)}")
    resto = [a for a in argumentos if not a.startswith("-")]
    acao, nomes = (resto[0], resto[1:]) if resto else ("", [])
    PACOTES.mkdir(parents=True, exist_ok=True)
    instalados = {p.name: versao_de(p.name) for p in sorted(PACOTES.iterdir())}
    antigos = [n for n, versao in instalados.items() if versao != CATALOGO[n][0]]
    lista_baixada = Path("/var/lib/treino/lista-do-apt")
    # O apt só sabe das versões novas depois de baixar a lista.
    visiveis = antigos if programa == "dnf" or lista_baixada.exists() else []

    def mostrar_antigos(quais):
        for nome in quais:
            aviso = f"   segurança: {FALHA[nome]}" if nome in FALHA else ""
            print(f"  {nome:<16}{instalados[nome]} -> {CATALOGO[nome][0]}{aviso}")

    if acao == "search" and nomes:
        for nome, (versao, descricao, _) in CATALOGO.items():
            if nomes[0].lower() in (nome + " " + descricao).lower():
                print(f"{nome} ({versao}): {descricao}")
        return
    if acao == "check-update" and programa == "dnf" or acao == "list" and opcoes & {"--upgradable", "--upgrades"}:
        mostrar_antigos(visiveis)
        if not visiveis:
            print("Nenhuma atualização conhecida." + (" Você já baixou a lista, com sudo apt update?"
                                                      if programa == "apt" and not lista_baixada.exists() else ""))
        return
    if acao == "list":
        for nome in sorted(instalados if "--installed" in opcoes else CATALOGO):
            print(f"{nome}  {instalados.get(nome, CATALOGO[nome][0])}{'  [instalado]' if nome in instalados else ''}")
        return
    if acao in ("info", "show") and nomes:
        if nomes[0] not in CATALOGO:
            sair(f"Erro: nenhum pacote chamado {nomes[0]}")
        print(f"Nome      : {nomes[0]}\nVersão    : {instalados.get(nomes[0], CATALOGO[nomes[0]][0])}\n"
              f"Instalado : {'sim' if nomes[0] in instalados else 'não'}\nDescrição : {CATALOGO[nomes[0]][1]}")
        return
    if acao not in ("install", "remove", "update", "upgrade", "full-upgrade"):
        sair(f"{programa}: este treino só conhece install, remove, search, list, info, update e upgrade"
             + (", além de check-update" if programa == "dnf" else ""))
    if quem.pw_uid != 0:
        if programa == "apt":
            sair("E: Could not open lock file /var/lib/dpkg/lock-frontend - open (13: Permissão negada)\nE: Você é root?")
        sair("A operação solicitada requer privilégios de superusuário. Faça login como root ou use o sudo.")
    if programa == "apt" and acao == "update":
        lista_baixada.touch()
        print("Lendo listas de pacotes... Pronto")
        print(f"{len(antigos)} pacote(s) podem ser atualizados. Rode 'apt list --upgradable' para vê-los."
              if antigos else "Todos os pacotes estão atualizados.")
        return
    if programa == "apt" and acao in ("upgrade", "full-upgrade") and nomes:
        sair("apt: o upgrade atualiza tudo. Para um pacote só: sudo apt install --only-upgrade <pacote>")
    for nome in nomes:
        if nome not in CATALOGO:
            sair(f"Erro: não foi possível encontrar o pacote {nome}")
        if nome not in instalados and (acao != "install" or "--only-upgrade" in opcoes):
            sair(f"O pacote {nome} não está instalado.")
    if acao in ("install", "remove") and not nomes:
        sair(f"{programa}: diga o pacote: {programa} {acao} <pacote>")

    if acao in ("update", "upgrade", "full-upgrade"):
        mudam = [n for n in visiveis if (not nomes or n in nomes) and ("--security" not in opcoes or n in FALHA)]
        verbo = "Atualizando"
    elif acao == "install":
        # No apt, o install de um programa antigo também o atualiza.
        mudam = [n for n in nomes if n not in instalados or (programa == "apt" and n in visiveis)]
        verbo = "Instalando"
    else:
        mudam, verbo = nomes, "Removendo"
    if not mudam:
        print("Nada a fazer." + (" Baixe antes a lista nova, com sudo apt update." if programa == "apt" and antigos
                                 and not visiveis else ""))
        return
    print(f"{verbo}:")
    mostrar_antigos([n for n in mudam if acao != "remove" and n in antigos])
    for nome in mudam:
        if acao == "remove" or nome not in antigos:
            print(f"  {nome:<16}{instalados.get(nome, CATALOGO[nome][0])}")
    if not opcoes & {"-y", "--yes", "--assumeyes"}:
        print("Continuar? [s/N]: ", end="", flush=True)
        if ler_linha().strip().lower() not in ("s", "sim", "y", "yes"):
            sair("Operação cancelada.")
    for nome in mudam:
        arquivo = Path("/usr/local/bin", nome)
        if acao == "remove":
            arquivo.unlink(missing_ok=True)
            (PACOTES / nome).unlink()
        else:
            arquivo.write_text(CATALOGO[nome][2], encoding="utf-8")
            arquivo.chmod(0o755)
            (PACOTES / nome).write_text(CATALOGO[nome][0])
    print("Concluído!")


# --- ssh: a outra máquina é esta mesma, com outro nome e outra /home

def ssh(quem, argumentos):
    resto = [a for a in argumentos if not a.startswith("-")]
    if not resto or len(resto) != len(argumentos):
        sair("Uso: ssh <usuário>@<máquina> [comando]")
    nome, arroba, maquina = resto[0].rpartition("@")
    nome = nome or quem.pw_name
    if maquina != "padaria":
        sair(f"ssh: Could not resolve hostname {maquina}: não conheço uma máquina com esse nome", 255)
    conhecidas = Path(quem.pw_dir, ".ssh/known_hosts")
    if not (conhecidas.exists() and "padaria" in conhecidas.read_text()):
        print("The authenticity of host 'padaria (10.0.0.7)' can't be established.\n"
              "ED25519 key fingerprint is SHA256:pInGu1mDoTr3in0PaDaR1a.\n"
              "Are you sure you want to continue connecting (yes/no)? ", end="", flush=True)
        if ler_linha().strip().lower() not in ("yes", "y", "sim"):
            sair("Host key verification failed.", 255)
        conhecidas.parent.mkdir(mode=0o700, exist_ok=True)
        anotar(conhecidas, "padaria ssh-ed25519 pInGu1mDoTr3in0PaDaR1a")
        for item in (conhecidas.parent, conhecidas):
            os.chown(item, quem.pw_uid, quem.pw_gid)
        print("Warning: Permanently added 'padaria' (ED25519) to the list of known hosts.")
    outra_casa = Path("/var/lib/treino/padaria")
    senha = perguntar(f"{nome}@padaria's password: ")
    certa = (outra_casa / "senha").read_text().split() if (outra_casa / "senha").exists() else []
    if [nome, senha] != certa:
        sair(f"{nome}@padaria: Permission denied (publickey,password).", 255)
    libc = ctypes.CDLL(None, use_errno=True)
    if libc.unshare(0x00020000 | 0x04000000) != 0:
        sair("ssh: " + os.strerror(ctypes.get_errno()), 255)
    subprocess.run(["mount", "--make-rprivate", "/"], check=True)
    subprocess.run(["mount", "--bind", outra_casa / "home", "/home"], check=True)
    libc.sethostname(b"padaria", 7)
    pessoa = pwd.struct_passwd((nome, "x", 1000, 1000, "", f"/home/{nome}", "/bin/bash"))
    ambiente = {**ambiente_novo(pessoa), "SSH_CONNECTION": "10.0.0.2 50000 10.0.0.7 22"}
    os.setgroups([])
    os.setresgid(1000, 1000, 1000)
    os.setresuid(1000, 1000, 1000)
    abrir_shell(pessoa, ambiente, True, " ".join(resto[1:]) or None)


def main():
    quem = pwd.getpwuid(int(sys.argv[1]))
    programa, argumentos = sys.argv[2], sys.argv[3:]
    # Quem foi chamado pelo setuid continua com os grupos de antes; daqui em diante, é o root por inteiro.
    os.setresgid(0, 0, 0)
    os.setresuid(0, 0, 0)
    if programa == "definir-senha":
        return definir_senha(*argumentos)
    if programa in ("dnf", "apt"):
        return pacotes(quem, argumentos, programa)
    return {"sudo": sudo, "su": su, "passwd": passwd, "responder": responder, "systemctl": systemctl,
            "journalctl": journalctl, "ssh": ssh}[programa](quem, argumentos)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print()
        sys.exit(130)
