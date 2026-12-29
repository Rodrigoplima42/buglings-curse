# Começando

O primeiro contato com a linguagem: mostrar algo na tela, escrever textos, deixar anotações e entender por que o espaço no começo da linha importa tanto.

## 1 `print`: mostrar algo na tela

O `print` mostra algo na tela. O que você quer mostrar vai entre os parênteses:

    print("Olá, mundo!")   # Olá, mundo!

[desenho anatomia_print] As partes de uma chamada.

`print` é uma função: um comando com nome, pronto para usar. Os parênteses entregam a ela o que deve ser mostrado, e é por isso que precisam abrir e fechar. O que está entre eles pode até ser outra chamada:

    print(len("gato"))   # 4

Antes de rodar, o Python lê o arquivo inteiro para conferir se ele faz sentido. Se falta um parêntese, essa leitura falha e nada roda, nem as linhas que estão certas. Esse tipo de problema se chama erro de sintaxe.

Onde se erra: às vezes o Python só percebe a falta mais adiante, e aponta uma linha que está certa. Se a linha apontada parece boa, olhe a de cima.

## 2 Textos e aspas

Todo texto precisa de aspas em volta. Tanto faz usar `"duplas"` ou `'simples'`, desde que o começo e o fim sejam iguais.

    print("Bom dia")   # Bom dia
    print('Bom dia')   # Bom dia

Para o Python, uma palavra solta é o nome de alguma coisa: uma variável, uma função. As aspas dizem "isto não é um nome, é um texto, guarde como está". Esse tipo de valor se chama string.

As aspas marcam onde o texto começa e onde termina, e não fazem parte dele. Por isso existem dois tipos: se o texto tem um deles dentro, use o outro em volta.

    print("Ela disse 'oi'")   # Ela disse 'oi'

Onde se erra: sem aspas, uma palavra sozinha dá `NameError`, porque o Python procura uma variável com esse nome e não acha. Duas palavras seguidas nem chegam a isso: dão erro de sintaxe.

## 3 O recuo é parte da linguagem

Em Python, o espaço no começo da linha tem significado: ele diz o que está dentro do quê. Uma linha comum começa encostada na margem.

Muitas linguagens usam chaves `{ }` para dizer o que está dentro do quê. O Python usa o espaço do começo da linha, chamado de recuo ou indentação. O que está no mesmo recuo faz parte do mesmo grupo.

    if 3 > 2:
        print("dentro do if")
    print("fora do if")

[desenho recuo] O recuo desenha os grupos: cada degrau é um bloco.

Um recuo só pode aumentar depois de uma linha que termina com dois pontos, como a do `if`. Em qualquer outro lugar, o Python não sabe a que aquela linha pertenceria e dá `IndentationError`.

Onde se erra: misturar tabs e espaços. Na tela parecem iguais, mas para o Python são diferentes. Use sempre 4 espaços.

## 4 Comentários

Comentários são anotações para pessoas. O Python ignora tudo o que vem depois de um `#`, até o fim da linha.

    # Esta linha não faz nada.
    print("Anotado!")   # Anotado!

Um programa é lido muito mais vezes do que é escrito, inclusive por você, meses depois. O comentário é o recado para essa pessoa. Um bom comentário conta o porquê, e não o que o código já diz:

    prazo = 30
    prazo = prazo + 2   # o correio atrasa na semana do Natal

Outro uso comum é desligar uma linha por um tempo, para testar o programa sem ela: basta colocar um `#` na frente.

Onde se erra: um `#` dentro de aspas não começa comentário nenhum. Ele é só mais um caractere do texto.

    print("Sala #3")   # Sala #3

## 5 `sep` e `end`: os ajustes do `print`

O `print` aceita vários valores, separados por vírgula, e coloca um espaço entre eles. Para trocar o espaço por outra coisa, use `sep`:

    print("a", "b")            # a b
    print("a", "b", sep="-")   # a-b

[desenho sep_end] O `sep` entra entre os valores, e o `end`, depois do último.

O que se coloca entre os parênteses de uma função se chama argumento. No `print`, há dois tipos. Os valores soltos são o que vai aparecer. Os que têm nome, como `sep`, são ajustes de como mostrar.

O `print` tem dois ajustes principais: `sep`, o que vai entre os valores, e `end`, o que vai depois do último. Se você não disser nada, `sep` é um espaço e `end` é uma quebra de linha. É por isso que cada `print` começa em uma linha nova.

    print(1, 2, 3, sep=" < ")   # 1 < 2 < 3

Onde se erra: esquecer as aspas do separador, ou colocar o ajuste antes dos valores. Os argumentos com nome ficam no fim.
