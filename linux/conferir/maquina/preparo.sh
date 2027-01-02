# Ajudas para montar as missões. Roda como root, em /home/aluno.

# grava <arquivo> [linha...]: cria o arquivo, com as pastas que faltarem.
grava() {
    mkdir -p "$(dirname "$1")"
    local arquivo=$1; shift
    if [ $# -gt 0 ]; then printf '%s\n' "$@" > "$arquivo"; else : > "$arquivo"; fi
}

# pessoa <nome> [senha]: cria um usuário com pasta pessoal.
pessoa() {
    useradd -m -s /bin/bash "$1" 2> /dev/null
    chmod 755 "/home/$1"
    python3 -I /usr/local/lib/treino/programas.py 0 definir-senha "$1" "${2:-$1}"
}

# fundo <usuário> <nome> <comando...>: deixa um processo rodando, com esse nome.
fundo() {
    local quem=$1 nome=$2; shift 2
    setsid setpriv --reuid "$quem" --regid "$quem" --clear-groups bash -c 'n=$1; shift; exec -a "$n" "$@"' - "$nome" "$@" \
        < /dev/null > /dev/null 2>&1 &
    disown
}

# servico <nome> <usuário> <descrição> <comando>: registra um serviço para o systemctl.
servico() {
    printf '[Unit]\nDescription=%s\n\n[Service]\nUser=%s\nExecStart=%s\n\n[Install]\nWantedBy=multi-user.target\n' \
        "$3" "$2" "$4" > "/etc/systemd/system/$1.service"
}

# instalado <pacote> [versão]: deixa um pacote já instalado, na versão mais nova ou em uma antiga.
instalado() {
    python3 -I /usr/local/lib/treino/programas.py 0 dnf install -y "$1" > /dev/null
    if [ -n "$2" ]; then echo "$2" > "/var/lib/treino/pacotes/$1"; fi
}
