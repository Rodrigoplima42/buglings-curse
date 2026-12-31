# Condições e laços

Escolher um caminho e repetir. O Ruby tem um jeito próprio de decidir o que é verdadeiro, e é nele que quem vem de outra linguagem tropeça.

## 17 `if`, `elsif` e `else`

O Ruby testa as condições de cima para baixo e fica com a primeira que for verdadeira. As outras nem são olhadas:

    nota = 7
    if nota >= 9
      puts "ótimo"
    elsif nota >= 6
      puts "bom"       # bom
    else
      puts "estude mais"
    end

[desenho degraus] A nota 7 para no segundo degrau. O que vem depois não é testado.

Não há parênteses nem chaves. Cada parte vai até o próximo `elsif`, `else` ou `end`.

O `if` também devolve um valor, o da última linha escolhida, e dá para guardá-lo:

    aviso = if nota > 5 then "passou" else "não passou" end
    aviso              # "passou"

Quando a ação é curta, o `if` pode vir no fim da linha:

    puts "parabéns" if nota >= 7   # parabéns

Onde se erra: escrever `=` em vez de `==`. Um guarda um valor, e dois comparam.

## 18 O que é falso no Ruby

Só duas coisas contam como falso: `false` e `nil`. Todo o resto é verdadeiro, até o 0, o texto vazio e a lista vazia.

    puts "zero vale" if 0      # zero vale
    puts "vazio vale" if ""    # vazio vale
    !nil                       # true
    !0                         # false

[desenho porta_da_verdade] Só `false` e `nil` ficam de fora. O 0 entra.

Em C, em JavaScript e em Python, o 0 é falso. Quem vem delas sempre tropeça aqui. A vantagem é que `if valor` quer dizer uma coisa só: o valor existe?

Para perguntar se está vazio, há métodos com nomes claros:

    0.zero?                    # true
    [].empty?                  # true
    3.positive?                # true

Combine condições com `&&` (e), `||` (ou) e `!` (não):

    idade = 20
    idade >= 18 && idade < 60  # true

Onde se erra: traduzir um programa de outra linguagem palavra por palavra.

## 19 `unless`

É um `if` com um "não". Fica bom quando se lê como uma frase:

    logado = false
    puts "entre primeiro" unless logado   # entre primeiro

Dois conselhos de quem usa Ruby há muito tempo:

- não use `unless` com `else`: troque por um `if`, na ordem direta
- não use `unless` com condições compridas ou com negações

O `until` é o mesmo truque para laços: repete até a condição ser verdadeira.

    n = 1
    n *= 2 until n > 50
    n                                     # 64

E o `? :` é um `if` curto, que cabe no meio de uma linha:

    logado ? "olá" : "tchau"              # "tchau"

Onde se erra: empilhar negações até ninguém entender a frase.

## 20 `nil`: a falta de valor

O `nil` é o jeito do Ruby de dizer "não há nada aqui". Aparece quando se procura algo que não existe:

    "abc".index("z")   # nil

Ele quase não tem métodos. Usá-lo como se fosse um texto derruba o programa, e é o erro mais comum do Ruby:

    nil.upcase         # NoMethodError: undefined method 'upcase' for nil

[desenho tres_reservas] Três jeitos de lidar com um valor que pode faltar.

O `||` devolve o primeiro lado, se ele valer, ou o segundo. O `||=` só guarda se ainda não houver valor. E o `&.` só chama o método se não for `nil`:

    cor = nil
    cor || "cinza"     # "cinza"
    cor ||= "verde"
    cor ||= "roxo"
    cor                # "verde"
    apelido = nil
    apelido&.upcase    # nil

Onde se erra: espalhar `&.` por todo lado. O `nil` passa adiante em silêncio, e o problema aparece longe de onde nasceu.

## 21 `case` e `when`

O `case` evita repetir a mesma variável em vários `if`:

    bicho = "gato"
    case bicho
    when "gato", "cachorro"
      puts "de casa"   # de casa
    when "onça"
      puts "do mato"
    end

Um `when` aceita mais que valores soltos. Vale uma faixa, uma classe ou um padrão de texto:

    valor = 3.5
    tipo = case valor
           when 1..3 then "de um a três"
           when Integer then "outro inteiro"
           when Float then "com casas"
           end
    tipo               # "com casas"

Por trás, o Ruby faz a pergunta ao `when`, com o sinal `===`. Uma faixa responde se contém o valor, e uma classe, se ele é dela:

    (1..5) === 3       # true
    Integer === 3      # true

[desenho quem_responde] O valor passa de um `when` ao outro. O primeiro que o aceita fica com ele.

Sem nada ao lado do `case`, cada `when` leva uma condição inteira, como um `elsif`.

Onde se erra: misturar as duas formas. Com um valor ao lado do `case`, escrever `when idade < 12` compara a idade com `true` ou `false`, e nunca bate.

## 22 `while`

Repete enquanto a condição for verdadeira, e a confere antes de cada volta:

    n = 1
    while n < 20
      n *= 3
    end
    n                  # 27

[desenho voltas] A pergunta vem antes de cada volta. Com 27, ela responde não.

Alguma coisa dentro do laço precisa aproximar a condição do fim. Se não, o programa fica preso. No terminal, Ctrl+C o interrompe.

Quando se sabe quantas vezes repetir, há um jeito melhor:

    3.times { print "oi " }
    puts               # oi oi oi
    1.upto(3) { |i| print i }
    puts               # 123

O trecho entre chaves é um bloco, a ideia mais importante do Ruby. O capítulo 7 é só sobre eles. Por causa deles, o `while` é raro: fica para quando não se sabe quantas voltas serão.

Onde se erra: esquecer de mudar a variável, ou mudar a variável errada.

## 23 Faixas

Uma faixa (`Range`) vai de um valor a outro:

    (1..5).to_a        # [1, 2, 3, 4, 5]
    (1...5).to_a       # [1, 2, 3, 4]
    ("a".."e").to_a    # ["a", "b", "c", "d", "e"]

[desenho dois_ou_tres] O terceiro ponto empurra o último número para fora.

Os três pontos são úteis com posições, que começam em 0. Em uma lista de 5 itens, `0...5` passa por todas.

A faixa não guarda os números, só o começo e o fim. Por isso, uma de um milhão não ocupa memória:

    (1..1_000_000).sum          # 500000500000
    (18..60).include?(33)       # true

O `_` no meio do número é só para facilitar a leitura.

Onde se erra: o erro de um a mais ou um a menos. Teste sempre as pontas.

## 24 `next` e `break`

O `next` abandona a volta atual e vai para a seguinte. O `break` abandona o laço:

    for n in 1..6
      next if n == 2
      break if n == 5
      print n, " "
    end
    puts               # 1 3 4

[desenho pular_ou_parar] O 2 é pulado. No 5, o laço acaba.

Os dois costumam vir no começo, com um `if` no fim da linha. Assim, os casos que não interessam saem logo do caminho.

O `loop` repete para sempre, até um `break`. É a melhor forma quando a hora de parar só se descobre no meio da volta:

    tentativas = 0
    loop do
      tentativas += 1
      break if tentativas == 3
    end
    tentativas         # 3

Em outras linguagens, o `next` se chama `continue`. Essa palavra não existe em Ruby.

Onde se erra: pôr o `next` antes da linha que muda a variável de um `while`. A variável não anda, e o laço não acaba.
