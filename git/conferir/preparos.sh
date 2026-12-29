# O que já existe no repositório quando cada seção começa: o "Aqui, X já está em um commit" do texto.
# O conferir.py roda a função pN antes dos exemplos da seção N, dentro de uma pasta vazia chamada repo.

hora=0
novo() { git init -q; }
grava() { printf '%s\n' "${@:2}" > "$1"; }

# commita mensagem [autor]: tudo o que mudou, uma hora depois do anterior.
commita() {
    hora=$((hora + 1))
    git add -A
    local quando="2026-01-10 0$hora:00:00 +0000" nome=${2:-Lia}
    GIT_AUTHOR_DATE=$quando GIT_COMMITTER_DATE=$quando GIT_AUTHOR_NAME=$nome GIT_AUTHOR_EMAIL=${nome,,}@exemplo.com \
        git commit -q --allow-empty -m "$1"
}
commits() { local m; for m; do commita "$m"; done; }

# servidor nome: ../nome.git vira o origin, com os branches daqui.
servidor() {
    git init -q --bare "../$1.git"
    git remote add origin "../$1.git"
    git push -q -u origin main
    git push -q origin --all
}
# bia servidor comando: a colega clona, roda o comando e envia o branch em que ficou.
bia() {
    git clone -q "../$1.git" ../bia
    (cd ../bia && git config user.name Bia && eval "$2" && git push -q origin HEAD)
}
# conflito: um arquivo com azul na base, verde no main e preto no branch.
conflito() {
    novo; grava cor.txt azul; commita A
    git switch -q -c "$1"; grava cor.txt preto; commita "Pinta de preto"
    git switch -q main; grava cor.txt verde; commita "Pinta de verde"
}

p2() { novo; }; p3() { novo; }; p4() { novo; }; p6() { novo; }; p8() { novo; }; p10() { novo; }; p17() { novo; }
p5() { novo; grava nota.txt um; commita A; }
p7() { novo; grava velho.txt a; commita A; }
p9() { novo; grava dados.csv 1,2; commita A; }
p11() { novo; grava sol.txt a; grava lua.txt a; commita A; grava sol.txt b; grava lua.txt b; }
p12() { novo; grava cor.txt azul; commita A; }
p13() { novo; grava ceu.txt sol; commita "Desenha o céu"; }
p14() { novo; grava sol.txt a; grava lua.txt a; commita A; }
p15() { p11; }
p16() {
    novo; grava ceu.txt sol lua mar rio um dois três quatro cinco vento; commita A
    sed -i 's/^sol$/sol forte/' ceu.txt; git add ceu.txt; sed -i 's/^vento$/vento frio/' ceu.txt
}
texto16() { git diff --staged | sed 1,4d; }
p18() { novo; grava oi.sh 'echo oi'; chmod -x oi.sh; commita A; }
p19() { novo; commits A B C; }
p20() { novo; commita "Pinta a porta" Lia; commita "Troca a porta" Rui; commita "Lava a porta" Lia; commita "Pinta o teto" Rui; }
p21() {
    novo; grava lua.txt a; grava mar.txt a; commita A
    grava lua.txt b; rm mar.txt; commita B
    grava sol.txt a; commita C
}
p22() { p19; }
p23() { p12; }
p24() { novo; grava ceu.txt sol lua; commita A Lia; grava ceu.txt sol "lua cheia"; commita B Rui; }
p25() { novo; grava ceu.txt sol; commita A; grava ceu.txt sol lua; commita B; grava ceu.txt sol "lua cheia"; commita C; grava ceu.txt sol; commita D; }
p26() { novo; grava cor.txt azul; commita A; grava cor.txt verde; commita B; }
p27() { novo; commits A B; git switch -q -c tema; commits D E; git switch -q main; commita C; }
p28() { novo; grava ceu.txt "lua nova"; commita A; grava ceu.txt "lua cheia"; commita B; }
p29() { p12; }
p30() { novo; grava sol.txt a; commita A; }
p31() { novo; commita A; grava porta.txt azul; commita "Pnita a porta"; }
p32() { novo; commita A; grava sol.txt a; commita "Desenha o céu"; }
p33() { p26; }
p34() { novo; grava sol.txt a; commita A; grava sol.txt b; grava lua.txt a; commita "Muda o céu todo"; }
p35() { novo; commits A B C; }
p36() { novo; grava cor.txt azul; commita A; grava cor.txt verde; commita "Pinta de verde"; git tag v2; }
p37() { novo; local l; for l in a b c; do grava $l.txt $l; commita ${l^}; done; }
p38() { p26; }
p39() { p30; }
p40() { novo; commits A B; }
p41() { p30; git switch -q -c noite; grava lua.txt a; commita B; git switch -q main; }
p42() { p12; git branch ideia; }
p43() { novo; commits A B; git switch -q -c tema; commits C D; git switch -q main; }
p44() { novo; commits A B; git switch -q -c tema; commita D; git switch -q main; commita C; }
p45() { novo; commits A B; git branch pronto; git switch -q -c ideia; commita C; git switch -q main; commita D; }
p46() { novo; commita A; git branch tema; }
p47() { p19; }
p48() { p40; }
p49() { p19; }
p50() { conflito noite; }
p51() { conflito noite; }
p52() {
    novo; grava lista.txt sal; commita A
    git switch -q -c outro; grava lista.txt sal alho; commita B
    git switch -q main; grava lista.txt sal arroz; commita C
    git merge -q outro > /dev/null || true
}
p53() { conflito noite; git merge -q noite > /dev/null || true; }
p54() {
    novo; grava sol.txt a; grava lua.txt a; commita A
    git switch -q -c limpeza; git rm -q lua.txt; commita B
    git switch -q main; grava lua.txt b; commita C
}
p55() {
    novo; grava cor.txt azul; grava som.txt a; commita A
    git switch -q -c outro; grava cor.txt preto; grava som.txt b; commita B
    git switch -q main; grava cor.txt verde; commita C
    git merge -q outro > /dev/null || true
}
p56() { p53; }
p57() { novo; grava nota.txt um; commita A; grava nota.txt um dois; }
p58() { p57; git branch ideia; }
p59() { p57; grava nova.txt a; }
p60() { novo; grava sol.txt a; grava lua.txt a; commita A; grava sol.txt b; git stash push -q -m "o sol"; grava lua.txt b; git stash push -q -m "a lua"; }
p61() { p5; grava nota.txt um dois; git stash push -q -m rascunho; grava nota.txt um três; git stash push -q -m outro; }
p62() { novo; commita A; }
p63() { p62; }
p64() { p19; }
p65() { novo; commita A; git tag beta; commita B; }
p66() { git init -q x; (cd x; commits A B; git clone -q --bare . ../ceu.git); rm -rf x; }
p67() { p62; git init -q --bare ../ceu.git; }
p68() { p62; servidor ceu; commita B; }
p69() { p62; servidor ceu; bia ceu "commita B Bia"; }
p70() { p30; servidor ceu; bia ceu "grava lua.txt a; commita 'Desenha a lua' Bia"; }
p71() { p69; commita C; }
p72() { p71; }
p73() { p62; servidor ceu; git switch -q -c tema; commita B; }
p74() { p62; servidor ceu; bia ceu "git switch -q -c noite; commita B Bia"; }
p75() { p62; git branch ideia; servidor ceu; }
p76() { p75; git fetch -q; git -C ../ceu.git branch -q -D ideia; }
p77() { p62; servidor ceu; commita B; git tag beta; }
p78() { p62; servidor velho; mv ../velho.git ../novo.git; }
p79() { p62; servidor ceu; git switch -q -c tema; grava cor.txt azul; commita B; git push -q -u origin tema; grava cor.txt verde; }
p80() { novo; commits A B; git switch -q -c tema; commita D; git switch -q main; commita C; git switch -q tema; }
p81() { conflito tema; git switch -q tema; }
p82() { novo; commita A; local i=0 m; for m in "Desenha o sol" ajuste "mais um"; do i=$((i + 1)); grava sol.txt $i; commita "$m"; done; }
texto82() { GIT_SEQUENCE_EDITOR='f() { sed "2,3s/^pick/fixup/" "$1" | head -n 3; }; f' git rebase -i HEAD~3 2> /dev/null; }
refaz() { GIT_SEQUENCE_EDITOR="sed -i '$1'" git rebase -q -i "$2"; }
p83() { novo; commits A asdf C; GIT_EDITOR='printf "Corrige\n" >' refaz '1s/^pick/reword/' HEAD~2 2> /dev/null; }
p84() { p37; refaz '1s/^pick/drop/' HEAD~2; }
p85() { p37; refaz '1{h;d};2G' HEAD~2; }
p86() { novo; commita A; grava sol.txt a; commita "Desenha o sol"; grava lua.txt a; commita "Desenha a lua"; grava sol.txt b; git add sol.txt; }
p87() { novo; commita A; git switch -q -c capa; commita B; git switch -q -c texto; grava c.txt c; commita C; grava d.txt d; commita D; }
p88() { novo; grava a.txt a; commita A; git switch -q -c outro; grava b.txt b; commita B; grava c.txt c; commita C; git switch -q main; }
p89() {
    novo; grava p.txt "sol 1" "lua 1"; commita A
    git switch -q -c outro; grava p.txt "sol 9" "lua 1"; commita B
    git switch -q main; grava p.txt "sol 1" "lua 5"; commita C
}
p90() { p19; git reset -q --hard HEAD~2; }
p91() { novo; commita A; git switch -q -c ideia; commita B; git switch -q main; }
p92() { novo; commita A; git switch -q -c tema; commita B; git switch -q main; commita C; git merge -q --no-edit tema; }
p93() { p57; git stash -q; }
p94() { novo; local i; for i in 1 2 3 4 5 6 7 8; do grava som.txt "$([ $i -lt 6 ] && echo bom || echo ruim)" $i; commita "Mudança $i"; done; }
p95() { novo; commita A; git branch ideia; }
p96() { p62; }
p97() { p62; }
p98() { p13; }
p99() { p40; }
p100() { novo; commita A; git switch -q -c tema; commita B; git switch -q main; commita C; }
