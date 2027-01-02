# Ajudas para conferir as missões. Roda como root, em uma cópia do processo principal da máquina.
C=/home/aluno

# confere <descrição> <comando...>
confere() {
    local texto=$1; shift
    if "$@" > /dev/null 2>&1; then echo "✓ $texto"; else echo "✗ $texto"; fi
}
nao() { ! "$@"; }

# A resposta dada com o comando responder, sem ligar para maiúsculas.
resposta() {
    local dada; dada=$(tail -n 1 /run/resposta)
    local certa; for certa in "$@"; do [ "${dada,,}" = "${certa,,}" ] && return 0; done
    return 1
}
confere_resposta() {
    local dada; dada=$(tail -n 1 /run/resposta)
    if [ -z "$dada" ]; then echo "✗ falta a sua resposta: responder <resposta>"
    elif resposta "$@"; then echo "✓ a resposta está certa"
    else echo "✗ \"$dada\" não é a resposta"; fi
}

arquivo() { [ -f "$1" ] && [ ! -L "$1" ]; }
pasta() { [ -d "$1" ] && [ ! -L "$1" ]; }
modo() { [ "$(stat -c %a "$1")" = "$2" ]; }
dono() { [ "$(stat -c %U "$1")" = "$2" ]; }
grupo() { [ "$(stat -c %G "$1")" = "$2" ]; }
contem() { grep -qF -- "$2" "$1"; }
igual() { cmp -s "$1" "$2"; }
no_grupo() { id -nG "$1" | tr ' ' '\n' | grep -qx "$2"; }
# pode <usuário> <r|w|x> <arquivo>
pode() { setpriv --reuid "$1" --regid "$(id -g "$1")" --init-groups test "-$2" "$3"; }
como() { local quem=$1; shift; setpriv --reuid "$quem" --regid "$(id -g "$quem")" --init-groups "$@"; }
ativo() { systemctl is-active --quiet "$1"; }
rodando() { pgrep -f -- "$1"; }

# Os shells que o aluno abriu: aqui <pasta> diz se algum está nela; ambiente <NOME=valor>, se algum tem a variável.
shells() {
    local p; for p in /proc/[0-9]*; do
        tr '\0' '\n' < "$p/environ" 2> /dev/null | grep -qx TREINO=1 && [ "$(cat "$p/comm")" = bash ] && echo "$p"
    done
}
aqui() { local p; for p in $(shells); do [ "$(readlink "$p/cwd")" = "$1" ] && return 0; done; return 1; }
umask_de_shell() { local p; for p in $(shells); do grep -q "^Umask:[[:space:]]*$1" "$p/status" && return 0; done; return 1; }
sem_shell_do_root() { local p; for p in $(shells); do [ "$(stat -c %u "$p")" = 0 ] && return 1; done; return 0; }
# versao <pacote> <versão>: o pacote está instalado nessa versão.
versao() { [ "$(cat "/var/lib/treino/pacotes/$1")" = "$2" ]; }
