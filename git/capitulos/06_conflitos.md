# Conflitos

Quando dois lados mudam o mesmo ponto, o git para e pergunta. Um conflito não é um erro: é uma decisão que só você pode tomar.

## 50 Por que o git para

O git compara cada lado com o último commit em comum. Se só um dos lados mudou uma linha, vale a mudança. Se os dois mudaram a mesma, de formas diferentes, não há regra que diga quem está certo. Só alguém que entende o projeto sabe.

[desenho mesma_linha] Os dois lados mudaram a mesma linha, e só você pode responder.

Aqui, os dois lados trocaram a cor, que era `azul`:

    git merge noite             # (conflito)
    git status --short          # UU cor.txt
    cat cor.txt
    # <<<<<<< HEAD
    # verde
    # =======
    # preto
    # >>>>>>> noite

As letras `UU` dizem que o arquivo está em conflito. As marcas são texto comum, escrito dentro do seu arquivo. O git espera que você o deixe como deve ficar. Depois disso, faltam dois passos:

    echo preto > cor.txt
    git add cor.txt
    git commit --no-edit -q
    git status --short          # (nada)

O `git add`, aqui, tem um sentido a mais: "este já está resolvido".

Editores como o VS Code reconhecem as marcas e mostram botões para escolher um lado ou os dois. O resultado é o mesmo.

Onde se erra: tratar o conflito como um erro seu. Ele é só uma pergunta, e aparece sempre que duas pessoas trabalham no mesmo ponto.

## 51 Parar no meio é permitido

Enquanto há um conflito, o repositório fica em um estado especial: o merge começou e não terminou. O `git status` avisa, e quase todos os outros comandos ficam limitados. Só há duas saídas, terminar ou desistir.

[desenho duas_saidas] De um merge parado só se sai por uma destas portas.

Aqui, o branch `noite` muda a mesma linha que o `main`:

    git merge noite             # (conflito)
    git status --short          # UU cor.txt
    git merge --abort
    git status --short          # (nada)
    cat cor.txt                 # verde

Tudo voltou a como estava antes. O outro branch também não mudou, e o merge pode ser tentado de novo amanhã, com o mesmo conflito.

Desistir é uma boa escolha quando o conflito é maior do que se esperava, ou quando é preciso falar com quem escreveu o outro lado.

As outras operações que param no meio têm a mesma saída: `git rebase --abort`, `git cherry-pick --abort` e `git revert --abort`.

Onde se erra: começar um merge com mudanças na pasta que não foram guardadas. O `--abort` pode não conseguir separá-las do resto. Faça antes um commit ou um `git stash`.

## 52 A resposta pode ser outra

As marcas mostram dois textos, mas não são duas opções. O arquivo resolvido é o que você escrever: um lado, o outro, os dois ou uma terceira coisa que não estava em nenhum.

[desenho tres_versoes] Comparar cada lado com a base mostra o que cada um queria.

Durante o conflito, o git guarda as três versões do arquivo, numeradas:

    git show :1:lista.txt       # sal
    git show :2:lista.txt
    # sal
    # arroz
    git show :3:lista.txt
    # sal
    # alho

A 1 é a base, como era antes de os dois mudarem. A 2 é a sua, e a 3, a que está chegando. Comparar cada lado com a base mostra a intenção: um queria acrescentar `arroz`, e o outro, `alho`. Vista assim, a resposta fica clara:

    printf 'sal\narroz\nalho\n' > lista.txt
    git add lista.txt
    git commit --no-edit -q

Em listas, os dois quase sempre cabem. Em um cálculo, é preciso pensar: juntar as duas linhas pode fazer a mesma conta duas vezes.

Onde se erra: escolher a sua versão por ser a que você conhece. O trabalho da outra pessoa some em silêncio, dentro de um merge que parece ter dado certo.

## 53 O seu e o deles

Durante um conflito, as versões dos dois lados estão guardadas. O `git checkout`, com um destes nomes, copia uma delas inteira para a pasta. *Ours* é "o nosso", o branch em que você está. *Theirs* é "o deles", o que está chegando.

[desenho ours_theirs] O arquivo inteiro vem de um lado só.

    head -n 1 cor.txt           # <<<<<<< HEAD
    git checkout --ours cor.txt
    cat cor.txt                 # verde
    git status --short          # UU cor.txt

Para o outro lado, é `git checkout --theirs cor.txt`. O arquivo está limpo, mas continua em conflito. Copiar não é decidir: falta o `git add` para dizer que está resolvido.

É a saída certa para arquivos que não dá para juntar linha a linha, como uma imagem ou um arquivo gerado por um programa.

Se você se arrepender e quiser as marcas de volta, há o `git checkout -m arquivo`.

Onde se erra: usar em um arquivo com vários trechos mudados. Só um estava em conflito, e os outros o git já tinha juntado sozinho. Com a versão inteira de um lado, o que veio do outro nesses trechos também se perde.

## 54 Existir ou não existir

Um lado disse "este arquivo não serve mais", e o outro, "este arquivo precisa de um ajuste". Não há linhas para comparar, e a pergunta é uma só: ele fica?

[desenho fica_ou_sai] Não há linhas para comparar. A pergunta é uma só.

Aqui, o `main` mudou o `lua.txt`, e o branch `limpeza` o apagou:

    git merge limpeza           # (conflito)
    git status --short          # UD lua.txt

As letras são os dois lados, na ordem de sempre: o seu e o deles. O `U` é "mudou", e o `D`, "apagou". Se fosse o contrário, seria `DU`.

O git deixa na pasta a versão que sobrou, sem marcas, para você olhar. O `git add` diz "fica", e o `git rm`, "sai". Depois, o commit:

    git rm -q lua.txt
    git commit --no-edit -q
    ls                          # sol.txt

Antes de deixar sair, veja o que a mudança fazia. Se ela corrigia um defeito, talvez o mesmo defeito exista no arquivo que tomou o lugar daquele.

Onde se erra: um arquivo que mudou de nome de um lado e de conteúdo do outro. Em geral, o git percebe e junta os dois. Quando o conteúdo mudou demais, ele vê um apagado e um novo, e o conflito é este.

## 55 Só o que falta decidir

Em um merge grande, o git resolve quase tudo e separa o que não conseguiu. O `git status` mostra os dois grupos:

    git status --short
    # UU cor.txt
    # M  som.txt
    git diff --name-only --diff-filter=U        # cor.txt

O `som.txt` só mudou de um lado. Ele já está preparado, com a versão nova, e não precisa de nada. A segunda linha lista só os que têm conflito, o que ajuda quando são muitos.

Dentro de um arquivo, vale a mesma ideia. Fora das marcas, está tudo junto e certo. Dentro delas, pode haver mais linhas do que as que de fato bateram: mudanças vizinhas entram no mesmo bloco. Por isso a resposta pode ser uma linha de um lado e a seguinte do outro.

[desenho fora_das_marcas] Fora das marcas, o git já juntou tudo.

Vá um arquivo por vez, com um `git add` em cada um que terminar. O status vai encurtando.

Onde se erra: terminar com `git commit -a`. O `-a` prepara tudo, inclusive os arquivos em que você ainda não mexeu, com as marcas dentro. O git aceita, e o merge sai quebrado.

## 56 O git confia em você

Para o git, as marcas são texto como outro qualquer. Quando você roda `git add` em um arquivo que estava em conflito, ele entende que está resolvido e não abre para conferir.

[desenho marcas] Para o git, as marcas são só mais três linhas do arquivo.

Aqui, há um merge parado em `cor.txt`:

    git diff --check
    # cor.txt:1: leftover conflict marker
    # cor.txt:3: leftover conflict marker
    # cor.txt:5: leftover conflict marker

Ele lista o arquivo e a linha de cada marca que sobrou. Depois do `git add`, use `git diff --staged --check`. E, para procurar no projeto inteiro, até no que já foi guardado, serve uma busca comum pelos sete sinais:

    git grep -c "^<<<<<<<"      # cor.txt:1

Em um programa, elas causam um erro de sintaxe, e alguém nota logo. Em um texto ou em uma página, podem ficar meses no ar.

Se já foram para um commit, não há segredo: conserte o arquivo e faça outro. O trabalho dos dois lados está ali, entre as marcas.

Onde se erra: apagar só as marcas e deixar as duas versões, uma embaixo da outra. O arquivo parece limpo, e a conta é feita duas vezes.
