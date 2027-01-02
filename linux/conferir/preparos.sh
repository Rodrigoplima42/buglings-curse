# O que cada seção já encontra pronto. Roda como root, em /home/aluno, dentro da máquina de treino, e não pode mostrar nada na tela.
# grava, pessoa, fundo, servico e instalado vêm de maquina/preparo.sh. VARIA=1 é lido pelo conferir.py: os números da seção mudam a cada vez.

# O sudo já pediu a senha há pouco.
comum() { mkdir -p /run/sudo; touch /run/sudo/1000; }
# Em um terminal, o curl não mostra a barra de progresso junto com a página.
_curl() { printf 'silent\nshow-error\n' > .curlrc; }

# 1. Andar pelas pastas
_musicas() { grava musicas/samba.mp3 a; grava musicas/forro.mp3 b; }
s_2() { _musicas; grava lista.txt arroz feijão; grava notas.txt "prova na sexta" "levar lápis"; truncate -s 15 lista.txt; truncate -s 24 notas.txt; }
s_3() { _musicas; }
s_4() { mkdir -p musicas/antigas; }
s_6() { _musicas; }

# 2. Criar, copiar, mover e apagar
s_11() { python3 -I -c '
import struct, sys, zlib
def parte(nome, dados): return struct.pack(">I", len(dados)) + nome + dados + struct.pack(">I", zlib.crc32(nome + dados))
open("foto.txt", "wb").write(b"\x89PNG\r\n\x1a\n" + parte(b"IHDR", struct.pack(">IIBBBBB", 16, 16, 8, 2, 0, 0, 0)) + parte(b"IDAT", zlib.compress(b"\0" * 784)) + parte(b"IEND", b""))'; mv foto.txt /tmp/f; mv /tmp/f foto.txt; }
s_13() { grava carta.txt "Querida vó"; mkdir documentos; grava fotos/praia.jpg a; grava fotos/serra.jpg b; }
s_14() { grava velho.txt oi; mkdir documentos fotos; }
s_15() { grava "meu mapa" x; grava lista.txt x; grava fotos/praia.jpg a; }
s_16() { touch foto-1.jpg foto-2.jpg foto-antiga.jpg gato.jpg lista.txt; }

# 3. Ler e procurar
_poema() { grava poema.txt "O rio corre." "A pedra fica."; }
s_17() { _poema; grava fim.txt "E a noite vem."; }
s_19() { local n=(Ana Beto Caio Dora Edu Fabi Gil Hugo Iara Joca Kika Leo Malu Nina Olga Pipo Quim Rita Sara Tom Ugo Vera Wado Xica Yara Zoe Bia Duda Zeca Ivo); for i in {0..29}; do echo "$((i + 1)) ${n[i]}"; done > corrida.txt; }
s_20() { _poema; }
s_21() { grava sistema.log "08:01 ligando" "08:02 erro ao abrir a porta" "08:03 porta aberta" "08:05 ERRO de rede" "08:07 erro de leitura"; }
s_22() { grava projeto/config/banco.conf "usuario = loja" "senha = trocar-depois"; grava projeto/leia-me.txt "A senha fica em config/banco.conf"; grava projeto/index.html oi; }
s_23() { grava fotos/2026/praia.jpg a; grava gato.jpg b; grava docs/certidao.pdf c; }
s_24() { grava fotos/praia.jpg a; grava fotos/serra.jpg b; }
s_25() { grava frutas.txt uva caju uva manga; }

# 4. Permissões
_escola() { pessoa maria; groupadd escola; usermod -aG escola maria; }
s_26() { _escola; grava notas.txt "Ana 10"; chown maria:escola notas.txt; chmod 640 notas.txt; MANTER_DONOS=1; }
s_27() { grava bomdia.sh '#!/bin/bash' 'echo "Bom dia!"'; }
s_28() { printf 'Querido\n\n' > diario.txt; }
s_29() { grava notas.txt "Ana 10"; }
s_30() { grava clube/senha.txt abacaxi; chmod 644 clube; }
s_31() { pessoa maria; grava pagina.html "<h1>Oi</h1>"; }
s_32() { grava segredos/cofre.txt oi; mkdir segredos/velhos; }
s_34() { pessoa maria; echo "sou da maria" > /tmp/aviso.txt; chown maria: /tmp/aviso.txt; }

# 5. Usuários e root
s_35() { _escola; }
s_36() { sed -i '1s/.*/root:!:20000:0:99999:7:::/' /etc/shadow; }
s_38() { pessoa maria; }
s_41() { _escola; }
s_42() { groupadd familia; usermod -aG familia aluno; chmod 755 /srv; }
s_43() { VARIA=1; }
s_44() { pessoa maria; }

# 6. Como o sistema se organiza
s_45() { grava notas.txt oi; mkdir .config; }
s_46() { mkdir -p /etc/padaria; printf '# A porta em que o site responde\nporta = 8080\n' > /etc/padaria/padaria.conf; }
s_47() { mkdir -p /var/log/loja; cd /var/log/loja; yes "ERRO: sem conexão com o banco, tentando de novo" | head -n 40000 > pagamentos.log; yes "GET /" | head -n 2000 > acessos.log; yes "loja no ar" | head -c 39 > inicio.log; echo >> inicio.log; cd /home/aluno; }
s_48() { VARIA=1; }
s_49() { echo "tudo certo por aqui" > /var/log/app.log; }
s_50() { grava musicas/samba.mp3 a; ln -s /home/aluno/musicas-velhas atalho; }

# 7. Processos
# O PID 812 é o que está escrito na página: o kernel deixa escolher o do próximo processo.
_radio() { cp /usr/bin/sleep /usr/local/bin/radio-da-vila; echo 811 > /proc/sys/kernel/ns_last_pid; setsid setpriv --reuid "$1" --regid "$1" --clear-groups radio-da-vila 3600 < /dev/null > /dev/null 2>&1 & for _ in {1..50}; do pgrep radio > /dev/null && break; sleep 0.02; done; }
s_51() { VARIA=1; pessoa maria; echo "unalias grep" >> .bashrc; _radio maria; }
s_54() { VARIA=1; }
s_55() { _radio aluno; }

# 8. O dia a dia
s_56() { grava fotos/praia.jpg a; grava fotos/serra.jpg b; }
s_57() { mkdir /tmp/r; echo a > /tmp/r/bolo.txt; echo b > /tmp/r/pudim.txt; tar -czf receitas.tar.gz -C /tmp/r bolo.txt pudim.txt; }
s_58() { grava trabalho/capa.txt a; grava trabalho/texto.txt b; echo oi | gzip > misterio; }
s_59() { mkdir musicas fotos; head -c 3100K /dev/urandom > musicas/samba.mp3; head -c 1100K /dev/urandom > fotos/praia.jpg; grava notas.txt oi; }
s_61() { grava bin/oi '#!/bin/bash' 'echo "Oi de qualquer lugar!"'; chmod +x bin/oi; }

# 9. Cuidar da máquina
_systemctl() { python3 -I /usr/local/lib/treino/programas.py 0 systemctl "$@" > /dev/null 2>&1; }
_padaria() { useradd -r padeiro 2> /dev/null; mkdir -p /srv/padaria; echo "Pão quentinho!" > /srv/padaria/index.html; servico padaria padeiro "Site da padaria" "/usr/bin/python3 -m http.server 8080 -d /srv/padaria"; }
_no_ar() { for _ in {1..50}; do curl -s -o /dev/null http://localhost:8080 && break; sleep 0.05; done; }
s_66() { _padaria; }
s_67() { useradd -r locutor 2> /dev/null; servico radio locutor "Rádio da vila" "/usr/bin/sleep infinity"; }
s_68() { VARIA=1; useradd -r padeiro 2> /dev/null; grava /opt/forno.sh '#!/bin/bash' 'echo "Forno 2.1"; echo "Lendo /etc/forno"; echo "ERRO: falta o temperatura.conf"; exit 1'; chmod 755 /opt/forno.sh; servico forno padeiro "Forno da padaria" /opt/forno.sh; _systemctl start forno; sleep 0.2; }
s_69() { _curl; _padaria; _systemctl start padaria; _no_ar; }
s_70() { mkdir -p /var/lib/treino/padaria/home/aluno; cp /etc/skel/.bash* /var/lib/treino/padaria/home/aluno/; chown -R 1000:1000 /var/lib/treino/padaria/home/aluno; echo "aluno sonho" > /var/lib/treino/padaria/senha; chmod 711 /var/lib/treino/padaria; mkdir .ssh; echo "padaria x" > .ssh/known_hosts; }

# 10. O servidor quebrado
s_71() { VARIA=1; _curl; useradd -r vila 2> /dev/null; mkdir -p /srv/vila /etc/vila; echo "Bem-vindo à vila" > /srv/vila/index.html; printf 'porta = 8080\nsenha = quero-quero\n' > /etc/vila/vila.conf; chmod 600 /etc/vila/vila.conf
    grava /opt/vila.sh '#!/bin/bash' 'if ! cat /etc/vila/vila.conf > /dev/null 2>&1; then echo "ERRO: não consigo ler o vila.conf"; exit 1; fi' 'exec python3 -m http.server 8080 -d /srv/vila 2> /dev/null'; chmod 755 /opt/vila.sh; servico vila vila "Site da vila" /opt/vila.sh; _systemctl start vila; sleep 0.2; }
