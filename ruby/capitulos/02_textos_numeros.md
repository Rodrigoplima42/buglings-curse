# Textos, números e símbolos

Cada valor sabe fazer certas coisas, e você pede com um ponto. Este capítulo mostra o que os textos e os números sabem fazer.

## 7 Inteiros e números com casas

O Ruby tem dois tipos principais de número: `Integer`, o inteiro, e `Float`, o que tem casas decimais. Entre dois inteiros, a divisão joga fora o resto:

    9 / 2            # 4
    9 / 2.0          # 4.5
    9.fdiv(2)        # 4.5

[desenho duas_divisoes] Se os dois são inteiros, o resultado também é. Basta um com casas para mudar tudo.

O método `fdiv` divide com casas sem mudar os números. Para converter uma variável, use `to_f`:

    total = 9
    total.to_f / 2   # 4.5

Os `Float` têm uma surpresa, que não é só do Ruby:

    0.1 + 0.2        # 0.30000000000000004

O computador guarda esses números em base 2, e 0,1 não cabe certinho. Para dinheiro, muita gente guarda tudo em centavos, como inteiro.

Onde se erra: usar `to_f` depois da divisão. Aí o resto já se perdeu.

    (9 / 2).to_f     # 4.0

## 8 O resto da divisão

O `%` divide e devolve o que sobrou:

    17 % 5           # 2
    20 % 5           # 0

Resto zero quer dizer divisão exata. Para saber se um número é par, o Ruby tem até um método:

    8.even?          # true
    7.odd?           # true

O `divmod` dá as duas respostas de uma vez. São 100 minutos em horas e minutos:

    100.divmod(60)   # [1, 40]

Outro uso é dar voltas. Depois das 23 horas vem a 0:

    (22 + 5) % 24    # 3

[desenho relogio] Das 22 horas, cinco para a frente dão 3.

Onde se erra: achar que `%` calcula porcentagem. Dez por cento de 50 é `50 * 10 / 100`.

## 9 Converter

O Ruby não adivinha se você quer somar ou juntar. Você diz, com um método:

    "42".to_i + 1    # 43
    "2.5".to_f * 2   # 5.0
    42.to_s + "!"    # "42!"
    "42" + 1         # TypeError

[desenho converter] `to_i` dá um número inteiro, `to_f`, um com casas, e `to_s`, um texto.

O `to_i` é bonzinho até demais. Ele lê os algarismos do começo e ignora o resto, sem reclamar:

    "12 ovos".to_i   # 12
    "ovos".to_i      # 0

O que se digita chega sempre como texto, com o método `gets`. O que se lê de um arquivo também.

Onde se erra: juntar dois textos que pareciam números. Não dá erro.

    "10" + "5"       # "105"

## 10 Contas com textos

O `+` junta, e o `*` repete:

    "guarda" + "-" + "chuva"   # "guarda-chuva"
    "ha" * 3                   # "hahaha"
    3 * "ha"                   # TypeError

Por que a ordem importa? No Ruby, quase todo sinal é um método do que está à esquerda. O texto sabe se repetir, mas o número só sabe se multiplicar por outro número.

[desenho quem_recebe] O sinal é um pedido a quem está à esquerda.

    5.+(3)                     # 8

Ninguém escreve assim, mas é o que acontece por trás.

Para alinhar textos em colunas, há métodos prontos:

    "oi".ljust(6) + "|"        # "oi    |"
    "oi".rjust(6) + "|"        # "    oi|"
    "oi".center(6, "*")        # "**oi**"

Onde se erra: tentar `"3" * "2"`. Os dois são textos, e nenhum sabe o que fazer.

## 11 Métodos de texto

Um método é algo que o valor sabe fazer. Chama-se com um ponto:

    "ruby".upcase                   # "RUBY"
    "RUBY".capitalize               # "Ruby"
    "ruby".reverse                  # "ybur"
    "ruby".size                     # 4
    "bom dia".sub("dia", "sono")    # "bom sono"

Como cada um devolve um valor novo, dá para emendar vários. Lê-se da esquerda para a direita:

    "  Oi  ".strip.downcase.reverse   # "io"

[desenho encadear] O que sai de um método entra no próximo.

O `sub` troca só a primeira vez que o trecho aparece, e o `gsub`, todas:

    "arara".gsub("a", "o")          # "ororo"

Os métodos que respondem sim ou não terminam com um ponto de interrogação:

    "ruby".include?("ub")           # true
    "".empty?                       # true

Onde se erra: escrever `upcase(nome)`. No Ruby, o valor vem antes: `nome.upcase`.

## 12 Pegar um pedaço

Cada letra tem uma posição, e a primeira é a 0. Números negativos contam do fim:

    fruta = "banana"
    fruta[0]         # "b"
    fruta[-1]        # "a"
    fruta[1..3]      # "ana"
    fruta[2..]       # "nana"

[desenho posicoes_da_fruta] As posições de `"banana"`, do começo e do fim. A faixa pega um pedaço.

Há dois tipos de faixa. Com dois pontos, o fim entra. Com três, ele fica de fora:

    fruta[0..2]      # "ban"
    fruta[0...2]     # "ba"

Uma posição que não existe devolve `nil`, que é "nada", e não um erro:

    fruta[99]        # nil

Onde se erra: começar a contar do 1. A primeira letra fica para trás.

## 13 Devolver ou mudar

Quase todos os métodos de texto devolvem um texto novo e deixam o original em paz:

    a = +"oi"
    a.reverse        # "io"
    a                # "oi"

Alguns têm um irmão com ponto de exclamação, que muda o próprio texto:

    a.upcase!
    a                # "OI"

[desenho novo_ou_mesmo] Sem o `!`, nasce outro valor. Com ele, muda o que já existia.

O `!` é um aviso: cuidado, este mexe no valor. E os que mudam têm uma armadilha. Quando não há nada a fazer, devolvem `nil`:

    a.upcase!        # nil

Por isso, não escreva `a = a.upcase!`. Se o texto já estiver em maiúsculas, você o perde.

Onde se erra: chamar o método sem `!` e esquecer do resultado. Não há aviso, porque não há erro nenhum.

## 14 Dois nomes para o mesmo valor

O `=` não copia. Ele amarra mais uma plaquinha ao mesmo valor. O `equal?` pergunta se são o mesmo, e o `dup` faz uma cópia:

    a = +"sol"
    b = a
    b.equal?(a)       # true
    a.dup.equal?(a)   # false

O `<<` acrescenta no próprio texto, e todas as plaquinhas veem a mudança:

    b << "eira"
    a                 # "soleira"

[desenho duas_placas] Duas plaquinhas no mesmo valor. A mudança feita por uma aparece na outra.

Já o `+=` cria um texto novo e muda só uma delas:

    b += "!"
    b                 # "soleira!"
    a                 # "soleira"

Com números isso nunca é problema: nenhum método muda o 5 por dentro.

O `+` na frente das aspas pede um texto que pode ser mudado. Os textos escritos no código estão a caminho de nascer todos congelados, e assim o programa funciona em qualquer versão do Ruby.

Onde se erra: passar um texto para um método e se surpreender ao ver que ele mudou.

## 15 Símbolos

Um símbolo é um nome, escrito com dois-pontos na frente. Serve para identificar coisas dentro do programa: uma opção, um estado, a chave de um dado.

    :aberto                  # :aberto
    :aberto == "aberto"      # false
    :sol.equal?(:sol)        # true
    "sol".equal?("sol")      # false

[desenho simbolo] Dois textos iguais são dois valores. O mesmo símbolo é sempre um só.

Um texto é para gente ler: pode ser cortado, aumentado e mostrado. Um símbolo não muda nunca. Dá para converter um no outro:

    "azul".to_sym            # :azul
    :azul.to_s.upcase        # "AZUL"

A regra prática: se vem do usuário ou vai para a tela, é texto. Se só o programa usa, é símbolo. Você vai vê-los muito nos hashes, no capítulo 6.

Onde se erra: ler um dado de um arquivo, que chega como texto, e comparar com um símbolo. Nunca bate, e não dá erro.

## 16 Formatar números

No molde do `format`, cada `%` marca o lugar de um valor:

    format("%.1f graus", 36.678)         # "36.7 graus"
    format("%03d", 7)                    # "007"
    format("%s tem %d anos", "Bia", 9)   # "Bia tem 9 anos"

| Marca | O que põe ali |
| `%d` | um número inteiro |
| `%03d` | um inteiro em três lugares, completado com zeros |
| `%.2f` | um número com duas casas |
| `%s` | um texto |

O resultado é um texto, e o número continua com todas as casas. Já o `round` serve para contas, e o `to_i` corta sem arredondar:

    3.14159.round(2)                     # 3.14
    7.9.to_i                             # 7

Para trocar o ponto por vírgula, basta um `sub(".", ",")` no fim.

Onde se erra: arredondar no meio das contas. As pequenas diferenças se acumulam. Arredonde só na hora de mostrar.
