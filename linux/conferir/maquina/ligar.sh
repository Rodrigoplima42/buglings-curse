# Monta a máquina de treino e fica atendendo os pedidos do pinguinlings. Roda como root de mentira
# para o computador e de verdade aqui dentro: só enxerga o /usr real, e ele é somente leitura.
# Uso: ligar.sh <pasta lib> <preparo do exercício> <conferência do exercício> <pasta vazia, onde montar>
set -e
export LC_ALL=C.UTF-8 PATH=/usr/local/bin:/usr/local/sbin:/usr/bin:/usr/sbin
lib=$1 preparo=$2 conferencia=$3
N=$4
mount --make-rprivate /
mount -t tmpfs -o mode=755 treino "$N"
mkdir -p "$N"/{usr,proc,dev,etc,home,root,run,tmp,srv,opt,mnt,media,var}
cat "$preparo" > "$N/run/preparo"; cat "$conferencia" > "$N/run/conferencia"
cat "$lib/preparo.sh" > "$N/run/ajuda_preparo"; cat "$lib/teste.sh" > "$N/run/ajuda_teste"

mount --bind /usr "$N/usr"
mount -o remount,bind,ro "$N/usr"
mount -t tmpfs -o mode=755 treino "$N/usr/local"
mkdir -p "$N"/usr/local/{bin,sbin,lib/treino,share}
for ligacao in bin sbin lib lib64 lib32; do
    if [ -L "/$ligacao" ]; then ln -s "usr/$ligacao" "$N/$ligacao"; fi
done

# --- /dev só com o necessário
for d in null zero full random urandom tty; do : > "$N/dev/$d"; mount --bind "/dev/$d" "$N/dev/$d"; done
ln -s /proc/self/fd "$N/dev/fd"; ln -s /proc/self/fd/0 "$N/dev/stdin"
ln -s /proc/self/fd/1 "$N/dev/stdout"; ln -s /proc/self/fd/2 "$N/dev/stderr"
mount -t proc proc "$N/proc"

# --- /etc: do computador só vem o que os programas do /usr precisam para funcionar
for item in alternatives ld.so.cache ld.so.conf ld.so.conf.d localtime man_db.conf manpath.config nanorc \
    terminfo DIR_COLORS inputrc services protocols locale.conf os-release debian_version fedora-release mime.types; do
    if [ -e "/etc/$item" ]; then cp -a --no-preserve=ownership "/etc/$item" "$N/etc/" 2>/dev/null || true; fi
done
cp -r "$lib/etc/." "$N/etc/"
chmod 000 "$N/etc/shadow" "$N/etc/gshadow"; chmod 440 "$N/etc/sudoers"
ln -sf /proc/mounts "$N/etc/mtab"

mkdir -p "$N"/var/{log/servicos,lib/treino/pacotes,tmp,cache,spool/mail,mail} "$N"/run/{lock,sudo}
chmod 1777 "$N/tmp" "$N/var/tmp"; chmod 700 "$N/root"
mkdir -p "$N"/etc/systemd/system/multi-user.target.wants
cp "$lib/programas.py" "$N/usr/local/lib/treino/"
cp /usr/bin/setpriv "$N/usr/local/lib/treino/vira"; chmod 4755 "$N/usr/local/lib/treino/vira"
for nome in sudo su passwd ssh systemctl journalctl dnf apt responder; do
    cat > "$N/usr/local/bin/$nome" <<F
#!/bin/sh
exec /usr/local/lib/treino/vira --reuid 0 --regid 0 --keep-groups /usr/bin/env python3 -I -X utf8 /usr/local/lib/treino/programas.py \$(id -u) $nome "\$@"
F
    chmod 755 "$N/usr/local/bin/$nome"
done
ln -s apt "$N/usr/local/bin/apt-get"

hostname treino
ip link set lo up 2>/dev/null || true
mkdir "$N/home/aluno"; cp -rT "$N/etc/skel" "$N/home/aluno"; chown -R 1000:1000 "$N/home/aluno"; chmod 755 "$N/home/aluno"
cp -rT "$N/etc/skel" "$N/root"

cd "$N"
mkdir -p .antes
pivot_root . .antes
umount -l /.antes; rmdir /.antes
cd /home/aluno
set +e

: > /run/resposta
source /run/ajuda_preparo
source /run/preparo > /run/preparo.saida 2>&1 || { echo "ERRO $(tr '\n' ' ' < /run/preparo.saida)"; exit 1; }
if [ -z "$MANTER_DONOS" ]; then chown -R --from=0:0 -h 1000:1000 /home/aluno; fi
if [ -s /run/preparo.saida ]; then echo "ERRO $(tr '\n' ' ' < /run/preparo.saida)"; exit 1; fi
chmod 700 /run/preparo /run/conferencia /run/ajuda_*
cat > /run/atender <<'F'
# Cada linha que chega é um pedido de conferência. Quando o pinguinlings fecha, a leitura acaba, este
# processo termina, e tudo o que há na máquina termina junto.
while read -r _; do
    ( cd /; source /run/ajuda_teste; source /run/conferencia ) < /dev/null 2>&1
    echo FIM
done
F
echo PRONTA
exec bash /run/atender
