# Condicionais

Até aqui, todas as linhas rodavam, uma depois da outra. Com as condições, o programa passa a escolher um caminho.

## 22 `if`: a condição e o bloco

O `if` roda um bloco só quando a condição é verdadeira. A linha dele termina com dois pontos, e o bloco vem recuado, com 4 espaços.

    temperatura = 32
    if temperatura > 30:
        print("Está calor")

    # Está calor

O `if` avalia a condição, que vira verdadeiro ou falso, e com isso decide se roda o bloco. Se for falso, o programa pula o bloco e segue pela linha seguinte a ele.

    saldo = 50
    if saldo < 100:
        print("Saldo baixo")
    print("Fim do extrato")

Os dois pontos dizem "aqui embaixo vem um bloco". Você vai vê-los em tudo o que tem bloco: `if`, `else`, `for`, `while`, `def`, `class`.

Não é preciso colocar parênteses em volta da condição, como em outras linguagens. Pode, mas o costume é não usar.

Onde se erra: esquecer os dois pontos é o erro de sintaxe mais comum do Python. A mensagem costuma dizer isso com todas as letras: `expected ':'`.

## 23 Onde o bloco começa e termina

É o recuo que diz o que faz parte do `if`. O costume são 4 espaços, e a maioria dos editores os coloca com a tecla Tab.

O bloco começa na primeira linha recuada depois dos dois pontos e termina na primeira linha que volta ao recuo anterior. Não há nenhuma palavra para fechar.

    chove = False
    if chove:
        print("Leve o guarda-chuva")
        print("Cuidado com as poças")
    print("Boa viagem")

Aqui, só aparece "Boa viagem". As duas primeiras linhas são do bloco, e a última, não.

Depois dos dois pontos é preciso haver pelo menos uma linha recuada, senão dá `IndentationError`. E todas as linhas do bloco precisam ter o mesmo recuo.

Onde se erra: o pior caso é o que não dá erro. Uma linha com recuo a mais ou a menos muda de bloco, e o programa roda, mas faz outra coisa.

## 24 `else`: um dos dois, nunca os dois

O `else` roda quando a condição é falsa. Ele fica na mesma coluna do `if` a que pertence.

[desenho bifurcacao] O caminho se divide e depois volta a ser um só.

O `if` com `else` divide o caminho em dois, e exatamente um deles roda. O `else` não leva condição: ele é "todo o resto", ou seja, tudo o que não passou no `if`.

    senha = "1234"
    if len(senha) >= 8:
        print("Senha boa")
    else:
        print("Senha curta")

É pelo recuo que o Python sabe de qual `if` é o `else`, o que importa quando há um `if` dentro do outro. Por isso os dois ficam exatamente na mesma coluna.

Onde se erra: um `else` no meio do caminho entre dois recuos não combina com nenhum `if`. A mensagem é `unindent does not match any outer indentation level`, ou seja, "este recuo não bate com nenhum dos de fora".

## 25 `elif`: uma cadeia de condições

Para testar outra condição quando a primeira falha, use `elif`. É a junção de *else* e *if* em uma palavra só.

`if`, `elif` e `else` formam uma cadeia só. O Python desce testando, roda o primeiro bloco cuja condição for verdadeira e pula o resto. No máximo um bloco roda. Pode haver quantos `elif` você quiser, e o `else` no fim é opcional.

    hora = 15
    if hora < 12:
        print("Bom dia")
    elif hora < 18:
        print("Boa tarde")
    else:
        print("Boa noite")

[desenho escada_elif] Com `hora = 15`, a primeira resposta "sim" decide, e o resto nem é olhado.

Vários `if` separados são outra coisa: cada um é testado por conta própria, e mais de um pode rodar. Trocando o `elif` por `if`, às 9 horas apareceriam "Bom dia" e "Boa tarde".

Onde se erra: escrever `else if`, como em outras linguagens. No Python, o `else` pede dois pontos logo depois dele.

## 26 A ordem das condições

O Python testa as condições de cima para baixo e fica com a primeira que for verdadeira. Por isso, comece pela mais exigente e vá descendo:

    nota = 9
    if nota >= 9:
        print("ótimo")
    elif nota >= 7:
        print("bom")
    elif nota >= 5:
        print("regular")

    # ótimo

Como só o primeiro bloco verdadeiro roda, uma condição larga colocada antes esconde as mais específicas. Se a primeira pergunta é "tem mais de 0 anos?", ninguém chega à segunda.

A ordem também trabalha a seu favor. Chegar ao segundo teste já quer dizer que o primeiro falhou, então não é preciso repetir:

    def faixa(idade):
        if idade < 12:
            return "criança"
        elif idade < 18:
            return "adolescente"
        return "adulto"

    faixa(15)   # 'adolescente'

Não foi preciso escrever `idade >= 12 and idade < 18`: quem tem menos de 12 já saiu na primeira.

Onde se erra: esse engano não dá erro. Teste valores que deveriam cair em cada faixa, principalmente os das divisas.

## 27 `=` guarda, `==` compara

Um `=` guarda um valor. Dois, `==`, comparam.

    semaforo = "verde"
    if semaforo == "verde":
        print("Pode seguir")

    # Pode seguir

O `=` é uma ordem: "guarde isto neste nome". O `==` é uma pergunta: "são iguais?", e a resposta é `True` ou `False`.

    x = 5
    x == 5   # True
    x == 8   # False

O `if` precisa de uma resposta para decidir. Uma ordem não responde nada, e por isso o Python recusa o `=` ali, com erro de sintaxe. Em C, a mesma troca é aceita: a variável muda de valor e o `if` segue o caminho errado. É um dos enganos mais famosos da programação, e o Python escolheu impedi-lo.

Onde se erra: o contrário também acontece, e sem erro. Uma linha com `x == 10` sozinha faz a pergunta, joga a resposta fora e não guarda nada.

## 28 Vazio vale como falso

Em uma condição, o Python aceita qualquer valor. O que é vazio ou zero vale como falso, e o resto, como verdadeiro. Por isso, para saber se um texto não está vazio, basta escrever `if texto:`.

[desenho vazios] Casca vazia é falso. Com qualquer coisa dentro, é verdadeiro.

Por dentro, o Python converte a condição em `True` ou `False`, como faz a função `bool`:

    bool("")    # False
    bool("0")   # True
    bool([0])   # True

`"0"` é um texto com um caractere, e `[0]` é uma lista com um item. Nenhum dos dois está vazio.

Valer como verdadeiro não é o mesmo que ser igual a `True`. `"oi" == True` dá `False`, porque um é texto e o outro não.

Onde se erra: quando o zero é uma resposta válida. Se a quantidade pode ser 0 ou `None`, "não informada", um `if` simples trata os dois do mesmo jeito. Nesse caso, pergunte se o valor é `None`.

## 29 `in`, e o que o `or` devolve

Uma armadilha clássica: `dia == "sábado" or "domingo"` não pergunta duas vezes pelo dia. A segunda parte é só o texto `"domingo"`, que não é vazio e vale sempre como verdadeiro. Para comparar com vários valores, use `in`:

    dia = "terça"
    dia in ("sábado", "domingo")          # False
    bool(dia == "sábado" or "domingo")    # True

O `or` não devolve sempre `True` ou `False`: ele devolve o primeiro lado que vale como verdadeiro. E ele separa a expressão em duas, cada uma avaliada sozinha. O que está de um lado não passa para o outro.

    "" or "sem nome"      # 'sem nome'
    "Ana" or "sem nome"   # 'Ana'

Esse uso, para dar um valor reserva, é bem comum. Mas é também o motivo da armadilha: um texto não vazio no segundo lado faz a condição inteira ser sempre verdadeira.

O `in` pergunta se um valor está dentro de um grupo. Ele funciona com listas, tuplas e também com pedaços de texto:

    3 in [1, 2, 3]      # True
    "as" in "casa"      # True
    "x" not in "casa"   # True

## 30 `match`: escolher entre valores

O `match` compara um valor com várias opções. Com `|`, um `case` aceita mais de um valor, e `case _` pega tudo o que sobrou.

Ele testa cada `case`, de cima para baixo, e roda o primeiro que combinar, e só ele. Não é preciso um `break`, como no `switch` de outras linguagens. O `match` existe desde o Python 3.10.

    def aviso(codigo):
        match codigo:
            case 200:
                return "deu certo"
            case 404 | 410:
                return "não existe"
            case _:
                return "não conheço"

    aviso(410)   # 'não existe'

Se nenhum `case` combinar, nada acontece e nada avisa. Uma função assim termina sem `return` e devolve `None`. O `case _` existe para isso.

Onde se erra: um nome solto depois de `case` não compara com a variável de mesmo nome. Ele aceita qualquer valor e o guarda ali.
