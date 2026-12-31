# Métodos

Um método dá nome a um pedaço do programa. Escreva uma vez, use em vários lugares, e quem lê entende pelo nome.

## 25 Criar um método

O `def` cria um método, e entre parênteses vão os valores que ele recebe:

    def area(largura, altura)
      largura * altura
    end

    area(3, 4)         # 12
    area(2, 5) + 1     # 11

[desenho maquina_area] Entram dois valores, cada um no seu nome. Sai um.

O valor da última linha é devolvido sozinho. A palavra `return` existe, mas só se usa para sair antes do fim.

Mostrar e devolver são coisas diferentes. Um método que devolve serve em contas, pode ser guardado ou mostrado. Um que só mostra não serve para mais nada.

Um bem curto pode ser escrito em uma linha, com `=`:

    def triplo(n) = n * 3
    triplo(5)          # 15

Onde se erra: deixar um `puts` de investigação na última linha. O método passa a devolver `nil`.

## 26 Sair antes

O `return` devolve um valor e sai na hora. O que vem depois não roda:

    def entrada(idade)
      return 0 if idade < 5
      return 10 if idade >= 60
      20
    end

    entrada(3)         # 0
    entrada(70)        # 10
    entrada(30)        # 20

[desenho saidas] Os casos especiais saem pelas portas do lado. O caminho normal segue reto.

Essa forma se chama *cláusula de guarda*. Os casos especiais saem logo no começo, e sobra o caminho normal, sem um `if` dentro do outro.

Um `return` sozinho devolve `nil`. Na última linha ele é permitido, mas não é o costume.

Onde se erra: vir de outra linguagem e pôr `return` em tudo. Funciona, só fica diferente do que os outros escrevem.

## 27 Valores padrão

O valor depois do `=` é usado quando o argumento não vem:

    def saudar(nome, saudacao = "Oi")
      "#{saudacao}, #{nome}!"
    end

    saudar("Ana")              # "Oi, Ana!"
    saudar("Ana", "Bom dia")   # "Bom dia, Ana!"
    saudar                     # ArgumentError

A mensagem desse erro conta quantos valores vieram e quantos eram esperados: "given 0, expected 1..2".

Os que têm padrão costumam vir por último, porque o Ruby preenche da esquerda para a direita. O padrão pode ser uma conta, até com os argumentos anteriores:

    def retangulo(largura, altura = largura)
      largura * altura
    end
    retangulo(5)               # 25

Ao contrário do Python, a conta é refeita a cada chamada. Uma lista vazia como padrão é nova toda vez.

Onde se erra: passar `nil` achando que o padrão será usado. O `nil` é um valor, e é ele que fica.

    saudar("Ana", nil)         # ", Ana!"

## 28 Argumentos com nome

Compare `reservar("Ana", 2, true)` com `reservar("Ana", pessoas: 2, janela: true)`. No segundo, dá para entender sem procurar o método.

    def reservar(nome, pessoas:, janela: false)
      "#{nome}, #{pessoas} pessoas, janela: #{janela}"
    end

    reservar("Ana", pessoas: 2)   # "Ana, 2 pessoas, janela: false"
    reservar("Ana")               # ArgumentError

[desenho encaixes_com_nome] Pela posição, a ordem decide. Pelo nome, cada valor acha o seu lugar.

Sem valor depois dos dois-pontos, o argumento é obrigatório. Com um valor, é opcional. Os comuns vêm primeiro.

Se a variável tem o mesmo nome do argumento, há um atalho:

    pessoas = 4
    reservar("Beto", pessoas:)    # "Beto, 4 pessoas, janela: false"

São ótimos para números soltos e para `true` e `false`, que sozinhos não dizem nada.

Onde se erra: escrever `pessoas = 2` na chamada, com igual. Isso cria uma variável e passa o valor pela posição.

## 29 Nomes que fazem perguntas

O `?` é só uma letra a mais no nome. Quem chama já sabe que vai receber `true` ou `false`:

    4.even?                    # true
    "ruby".start_with?("r")    # true
    nil.nil?                   # true

Para criar o seu, não é preciso `if`. A comparação já é a resposta:

    def quente?(graus)
      graus > 30
    end
    quente?(35)                # true

Escrever "se for maior que 30, `true`, senão, `false`" é dizer a mesma coisa duas vezes.

Só métodos podem ter `?` no nome. Variáveis, não.

Onde se erra: deixar um espaço, como em `quente? (35)`, ou confundir com o `? :` das condições curtas.

## 30 Métodos com `!`

O `!` não faz nada sozinho. É um costume, que avisa: há duas versões deste método, e esta pede mais cuidado. Quase sempre, porque muda o próprio objeto.

    letras = ["b", "a"]
    letras.sort        # ["a", "b"]
    letras             # ["b", "a"]
    letras.sort!
    letras             # ["a", "b"]

Nem todo método que muda tem o sinal. O `<<` e o `delete` mudam e não avisam, porque não existe uma versão deles que não mude.

Mudar uma lista que veio de fora pode surpreender quem chamou. Na dúvida, devolva uma nova e deixe a decisão para quem chamou:

    notas = [7, 3]
    notas = notas.sort
    notas              # [3, 7]

Onde se erra: guardar o resultado de um método com `!`. Se não havia nada a mudar, ele devolve `nil`.

    [1, 2].uniq!       # nil

## 31 Quantos valores vierem

No `def`, o `*` junta os valores que sobrarem em uma lista:

    def convidar(anfitriao, *convidados)
      "#{anfitriao} chamou #{convidados.size}"
    end

    convidar("Lia", "Ana", "Beto")   # "Lia chamou 2"
    convidar("Lia")                  # "Lia chamou 0"

Na chamada, ele faz o contrário: abre uma lista em valores separados.

    def area(a, b) = a * b
    medidas = [3, 4]
    area(*medidas)                   # 12

[desenho asterisco] No `def`, o asterisco junta. Na chamada, ele separa.

O `puts` é um método assim, e por isso aceita vários valores de uma vez. Com dois asteriscos, `**` faz o mesmo para os argumentos com nome, e os junta em um hash.

Onde se erra: passar uma lista inteira a um método com `*`. Chega uma lista dentro de outra. Abra-a com o asterisco.

## 32 Repartir uma lista em variáveis

Com vários nomes à esquerda, cada um recebe um item:

    dia, mes = [25, 12]
    mes                # 12

Dá para trocar dois valores de lugar sem uma terceira variável:

    a, b = 1, 2
    a, b = b, a
    [a, b]             # [2, 1]

[desenho repartir] Cada nome fica com o item da sua posição.

Se há mais nomes que itens, sobra `nil`. Se há mais itens que nomes, o resto é ignorado:

    x, y = [1]
    y                  # nil

Um método devolve sempre uma coisa só. Quando você quer duas, ele devolve uma lista, e quem chama reparte. Com três ou mais, os nomes de um hash ou de uma classe ajudam a não trocar as posições.

Onde se erra: inverter a ordem. O Ruby não sabe o que cada nome quer dizer. Ele só segue as posições.

## 33 Cada método tem as suas variáveis

Uma variável criada fora não existe dentro, e uma criada dentro some quando o método acaba:

    def calcular
      segredo = 42
      segredo + 1
    end

    calcular           # 43
    segredo            # NameError

[desenho parede] O método é uma sala fechada. Só entra o que for passado, e só sai o que for devolvido.

Parece chato, mas é uma proteção. Dá para ler um método sem se preocupar com o resto do programa, e dois métodos podem usar o mesmo nome sem atrapalhar um ao outro.

Já as constantes, com letra maiúscula, são vistas de dentro:

    TAXA = 5
    def cobrar(valor) = valor + TAXA
    cobrar(100)        # 105

Um `if` ou um `while` não fecha a porta: o que nasce dentro deles continua existindo depois.

Onde se erra: vir do JavaScript ou do Python, em que a função enxerga as variáveis de fora.
