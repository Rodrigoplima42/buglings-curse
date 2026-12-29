# Textos

Montar mensagens, recortar pedaços, limpar o que a pessoa digitou. O tipo dos textos se chama `str`, de *string*, e vem com muita coisa pronta.

## 50 f-strings: valores dentro do texto

Com um `f` antes das aspas, o que estiver entre chaves é trocado pelo valor:

    nome = "Caio"
    f"Olá, {nome}!"   # 'Olá, Caio!'

O `f` antes das aspas avisa que há código dentro do texto. O Python calcula o que está entre as chaves, transforma em texto e coloca ali. Pode ser uma variável, uma conta ou até uma chamada de função:

    preco = 4
    f"3 cafés: {preco * 3} reais"   # '3 cafés: 12 reais'
    f"{preco=}"                     # 'preco=4'

O segundo jeito, com um `=` no fim, mostra o nome junto com o valor. É ótimo para investigar um problema.

O texto é montado na hora em que a linha roda. Se a variável mudar depois, ele não muda junto.

Onde se erra: sem o `f`, as chaves são caracteres comuns, e o Python não avisa. Para mostrar uma chave de verdade em um texto com `f`, escreva-a duas vezes: `{{`.

## 51 Formatar valores

Dentro das chaves, dois pontos dizem como mostrar o valor:

    f"{3.5:.2f}"       # '3.50'
    f"{42:04}"         # '0042'
    f"{1234.5:,.2f}"   # '1,234.50'

[desenho formato] As partes da receita, na ordem em que aparecem.

O Python usa o padrão dos Estados Unidos, com o ponto nos decimais e a vírgula nos milhares.

O que vem depois dos dois pontos é uma receita de aparência. A variável continua com o mesmo número: só o texto montado muda. Por isso, deixe para formatar no fim, na hora de mostrar, e faça as contas com o valor original.

    f"{0.256:.1%}"    # '25.6%'
    f"{'oi':>6}"      # '    oi'
    f"{'oi':<6}|"     # 'oi    |'
    f"{1500000:,}"    # '1,500,000'

O `%` multiplica por 100 e põe o sinal. O `>` e o `<` alinham à direita e à esquerda, em um espaço do tamanho pedido, e servem para montar colunas.

As partes têm ordem: primeiro o preenchimento e a largura, depois a vírgula dos milhares, depois o ponto com as casas e, por fim, o tipo, como `f` para decimais.

Onde se erra: esquecer o `f` do tipo. Em `.2f` são duas casas depois do ponto, mas em `.2` são dois algarismos no total.

## 52 Posições

Cada letra tem uma posição, a partir do 0. As negativas contam do fim: -1 é a última, -2 é a penúltima.

[desenho posicoes] Cada letra tem dois endereços: um a partir da cabeça, outro a partir do rabo.

A posição diz a distância até o começo. A primeira letra está a zero passos do início, a segunda, a um. Quase todas as linguagens contam assim.

    nome = "Marina"
    nome[2]               # 'r'
    nome[-2]              # 'n'
    nome[len(nome) - 1]   # 'a'

Em um texto de 6 letras, as posições vão de 0 a 5. A posição 6, igual ao tamanho, já está fora e dá `IndexError`.

As negativas são um atalho do Python: ele soma o tamanho por você. Assim, não é preciso saber quantas letras há para chegar ao fim.

Onde se erra: usar o tamanho como posição, ou esperar que `-0` seja a última. Menos zero é zero, ou seja, a primeira.

## 53 Fatias

`texto[a:b]` pega o pedaço que começa na posição `a` e vai até antes da `b`. Sem o primeiro número, começa do início. Sem o segundo, vai até o fim.

    "prosa"[:3]   # 'pro'
    "prosa"[3:]   # 'sa'

Em uma fatia, pense nos números como marcas entre as letras, e não em cima delas. A fatia é o que está entre duas marcas:

[desenho fatias] `"prosa"[1:4]`: corte na marca 1 e na marca 4, e fique com o meio.

    "prosa"[1:4]     # 'ros'
    "prosa"[-2:]     # 'sa'
    "prosa"[::-1]    # 'asorp'
    "prosa"[2:100]   # 'osa'

Daí saem duas facilidades. O tamanho é a subtração: de 1 a 4 são 3 letras. E `t[:n]` com `t[n:]` dão o texto inteiro, sem repetir nem perder nada.

O terceiro número é o passo, e -1 anda para trás. Diferente de uma posição sozinha, uma fatia que passa do fim não dá erro: ela pega o que houver.

As fatias valem também para listas e tuplas.

## 54 Textos não mudam

Depois de criado, um texto não pode ser alterado por dentro. O que se faz é criar outro. O `replace` devolve um texto novo com a troca feita:

    frase = "café frio"
    frase = frase.replace("frio", "quente")
    frase   # 'café quente'

É o que se chama de tipo *imutável*. Isso permite que vários nomes apontem para o mesmo texto sem risco de um alterar o do outro, e que um texto sirva de chave em um dicionário.

O que muda é a variável, que pode passar a se referir a um texto novo. Trocar o valor de um nome é permitido. Trocar uma letra dentro do valor, não: dá `TypeError`.

    "banana".replace("a", "o")      # 'bonono'
    "banana".replace("a", "o", 1)   # 'bonana'

O `replace` troca todas as ocorrências, a menos que você diga quantas.

Também dá para montar um texto novo com fatias e o `+`, aproveitando os pedaços que servem.

Onde se erra: chamar o `replace` e não guardar o que ele devolve. O original continua igual.

## 55 Métodos de texto

Os métodos de um texto não o alteram: devolvem um novo. Estes são os mais usados:

| Método | O que devolve |
| `texto.strip()` | o texto sem os espaços das pontas |
| `texto.upper()` | tudo em maiúsculas |
| `texto.lower()` | tudo em minúsculas |
| `texto.replace("a", "b")` | o texto com a troca feita |
| `texto.startswith("a")` | `True` se começa assim |
| `texto.count("a")` | quantas vezes aparece |

Um método é uma função que pertence a um valor, chamada com um ponto. Como o texto não muda, todos os métodos dele devolvem um resultado novo, e cabe a você guardá-lo.

Como o resultado também é um texto, dá para emendar um método no outro. A leitura é da esquerda para a direita:

    "Ana Maria".lower()                # 'ana maria'
    "relatorio.pdf".endswith(".pdf")   # True
    "  oi ".strip().capitalize()       # 'Oi'
    "arara".count("a")                 # 3

O `strip` só limpa as pontas. Os espaços do meio ficam.

Um uso clássico é padronizar o que a pessoa digitou antes de comparar: `" Sim "` e `"sim"` passam a ser iguais.

Onde se erra: esquecer os parênteses. Sem eles, você tem o método, e não o texto novo.

## 56 `split` e `join`

O `split` separa um texto em uma lista, e o `join` junta uma lista em um texto:

    "a b c".split()        # ['a', 'b', 'c']
    "-".join(["a", "b"])   # 'a-b'

[desenho split_join] Um corta, o outro cola. O separador some na ida e volta na volta.

O `join` é um método do separador, e não da lista. Parece ao contrário, mas é assim mesmo.

`split` corta o texto no separador e devolve uma lista. Sem dizer o separador, ele corta em qualquer sequência de espaços e ignora os das pontas. Com um separador escolhido, cada um conta, e dois seguidos deixam um texto vazio no meio:

    "a,b,,c".split(",")             # ['a', 'b', '', 'c']
    " e ".join(["pão", "queijo"])   # 'pão e queijo'

O `join` é do separador porque assim ele aceita qualquer coisa que se possa percorrer: lista, tupla, conjunto. Se fosse da lista, cada um desses tipos precisaria ter o seu.

O separador só entra entre os itens, nunca depois do último. É por isso que se prefere o `join` a somar textos em um laço.

Onde se erra: juntar números. O `join` só aceita textos, e com outro tipo dá `TypeError`.

## 57 A barra invertida

Dentro de um texto, `\` começa um código especial: `\n` pula linha, e `\t` dá um espaço grande. Para uma barra de verdade, escreva `\\` ou coloque um `r` antes das aspas, que desliga os códigos.

    print("C:\\novo\\teste")   # C:\novo\teste
    print(r"C:\novo\teste")    # C:\novo\teste

Alguns caracteres não dá para digitar dentro das aspas, como a quebra de linha. A barra invertida resolve: ela e o caractere seguinte formam um código, que vale por um caractere só.

    len("a\nb")    # 3
    len(r"a\nb")   # 4

No primeiro, `\n` é uma quebra de linha. No segundo, o `r` desliga os códigos, e ali estão mesmo uma barra e um n.

Os mais usados são `\n` (nova linha), `\t` (tabulação), `\"` (aspas dentro de aspas) e `\\` (uma barra).

O `r` é útil em caminhos do Windows e em expressões regulares, que têm muitas barras.

Onde se erra: a barra seguida de uma letra que não forma código, como em `"\d"`. Por enquanto o Python só avisa e mantém a barra, mas isso ainda vai virar erro.

## 58 `input`: ler do teclado

`input()` espera a pessoa digitar uma linha e a devolve, sempre como texto. Para fazer contas, converta:

    nome = input()
    idade = int(input())
    print(nome, "faz", idade + 1, "no ano que vem")

Se a pessoa digitar Ana e depois 20, aparece "Ana faz 21 no ano que vem".

O programa fica parado até a pessoa apertar Enter. O Python não tenta adivinhar se o que ela digitou é um número: 007 pode ser um código, e um CEP pode começar com zero. Quem sabe é você, e por isso a conversão é sua.

    texto = "7"
    texto * 3        # '777'
    int(texto) * 3   # 21

Você pode passar um recado, que aparece antes do cursor: `input("Seu nome: ")`. O Enter do fim não vem junto.

Onde se erra: somar o que veio do `input` com um número dá `TypeError`, porque um é texto. E se a pessoa digitar algo que não é número, a conversão dá `ValueError`. Mais adiante, você verá como tratar isso.
