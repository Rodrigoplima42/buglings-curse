# A descida do gradiente

Imagine um morro no escuro. Você não vê o fundo, mas sente com o pé para que lado o chão desce. Repetir isso muitas vezes, com um passo de cada vez, é como toda rede neural aprende.

## 13 A derivada, sem susto

A derivada é a inclinação do chão no lugar em que você está. Para medi-la, dê um passinho e veja quanto a altura mudou, dividindo pelo tamanho do passinho:

    f = lambda x: 5 * x + 2
    h = 0.001
    round((f(10 + h) - f(10)) / h, 3)       # 5.0

[desenho derivada] O sinal diz para que lado sobe, e o tamanho, quanto é íngreme.

Em uma reta, a inclinação é a mesma em todo lugar. Em uma curva, muda de ponto para ponto. Na curva de `x ** 2`:

| Onde | Inclinação | O chão |
| `x = -2` | -4 | desce |
| `x = 0` | 0 | plano |
| `x = 3` | 6 | sobe bastante |

Onde ela é zero, o chão é plano, e ali pode ser o fundo do vale. É só disso que você precisa para treinar qualquer rede.

Onde se erra: usar um passinho pequeno demais, como `1e-16`. O computador arredonda, `x + h` fica igual a `x`, e o resultado é zero.

## 14 Medir dos dois lados

Medir só para a frente erra um pouco, porque a curva já mudou de inclinação no fim do passinho. Dando um para cada lado, os dois enganos quase se cancelam. Aqui, o valor certo é 12:

    f = lambda x: x ** 3
    h = 0.1
    round((f(2 + h) - f(2)) / h, 2)                 # 12.61
    round((f(2 + h) - f(2 - h)) / (2 * h), 2)       # 12.01

[desenho dois_lados] De um ponto ao outro são dois passinhos, e por isso se divide por `2 * h`.

Isso funciona com qualquer função, sem saber nada dela. O defeito é a demora: são duas contas inteiras para cada parâmetro. Uma rede com um milhão deles precisaria de dois milhões de contas para dar um passo.

Por isso existe o backpropagation, do capítulo 5, que acha todas as inclinações de uma vez. A medida continua útil para conferir se a conta esperta está certa.

Onde se erra: esquecer os parênteses. Em `/ 2 * h`, o Python divide por 2 e depois multiplica por `h`.

## 15 Poucas fórmulas bastam

Para contas conhecidas, a inclinação tem fórmula, e estas resolvem quase tudo daqui até o fim:

| Função | Inclinação |
| `3 * x` | `3` |
| `x + 7` | `1` |
| `x ** 2` | `2 * x` |
| `exp(x)` | `exp(x)` |
| `log(x)` | `1 / x` |

O número somado some, porque só levanta o morro, sem mudar a ladeira. O que multiplica fica. E o `2 * x`? Pense em um quadrado de lado `x`. Quando o lado cresce um pouquinho, a área ganha duas tiras finas, cada uma com o comprimento do lado.

[desenho tiras] A área nova são duas tiras de comprimento `x`. O cantinho quase não conta.

    x, h = 3, 0.001
    round(((x + h) ** 2 - x ** 2) / h, 2)           # 6.0

Não é preciso decorar. Na dúvida, meça.

Onde se erra: confundir o valor com a inclinação. Em `x = 0`, o valor de `x + 7` é 7, mas a inclinação é 1.

## 16 Descer o morro

Esta linha é o coração do aprendizado de uma rede: `x = x - taxa * inclinacao`.

Ela serve dos dois lados do vale. À direita do fundo, a inclinação é positiva, e `x` diminui. À esquerda, é negativa, menos com menos dá mais, e `x` aumenta. Descendo por `x ** 2`:

    x = 10.0
    for passo in range(3):
        x = x - 0.25 * (2 * x)
    x                           # 1.25

[desenho descida] Perto do fundo, o chão fica plano, e os passos diminuem sozinhos.

Ninguém precisou dizer onde era o fundo. O número que multiplica, 0.25, é a taxa de aprendizado, e quem a escolhe é você.

Com vários parâmetros, há uma inclinação para cada um. A lista de todas se chama gradiente, e daí vem o nome: descida do gradiente.

Onde se erra: trocar o sinal. O erro cresce a cada passo, até virar `inf` ou `nan`.

## 17 A taxa de aprendizado

É o número mais importante que você escolhe ao treinar. Vinte passos na tigela `x ** 2`, começando em 5, com quatro taxas:

    for taxa in (0.01, 0.1, 0.5, 1.1):
        x = 5.0
        for passo in range(20):
            x = x - taxa * 2 * x
        print(taxa, round(x, 3))
    # 0.01 3.338
    # 0.1 0.058
    # 0.5 0.0
    # 1.1 191.688

[desenho taxas] Pequena, não chega. Boa, chega. Grande demais, cada passo cai mais longe que o anterior.

A primeira ainda está longe, a segunda chegou perto, e a terceira caiu no fundo em um passo só, sorte de uma tigela perfeita. A quarta fugiu.

Para escolher, tente: 0.1, 0.01, 0.001. Se o erro sobe ou treme muito, diminua. Se ele desce como uma lesma, aumente.

Onde se erra: ver o erro virar `nan` e procurar um defeito no código. A primeira coisa a tentar é dividir a taxa por 10.

## 18 Quando parar

Há três jeitos de decidir:

- depois de um número fixo de passos, o mais usado
- quando a inclinação é quase zero
- quando o erro em dados separados para de melhorar, o melhor para redes

Quase zero vale para os dois lados, e por isso se usa o valor absoluto:

    -8 < 0.001                  # True
    abs(-8) < 0.001             # False
    abs(-0.0004) < 0.001        # True

[desenho plano_engana] Chão plano nem sempre é o fundo.

Pode ser um degrau no meio da descida, ou o fundo de um vale menor, com outro mais fundo ao lado. Em redes, com milhares de direções, quase sempre sobra alguma por onde descer, e isso atrapalha menos do que se pensava.

Onde se erra: um `while` que só para pela inclinação. Se a taxa for grande demais, ele não para nunca. Ponha também um limite de passos.

## 19 A culpa do peso

O erro de um exemplo é `(peso * x - y) ** 2`. A inclinação em relação ao peso sai em duas partes: o quadrado dá `2 * (peso * x - y)`, e o que está dentro dele dá `x`. As duas se multiplicam, e o porquê disso é a regra da cadeia, da seção 51:

    peso, x, y = 1.0, 3.0, 9.0
    2 * (peso * x - y) * x      # -36.0

[desenho culpa_do_peso] Quanto maior o engano e maior a entrada, maior a culpa do peso.

O resultado é negativo: aumentar o peso diminui o erro. Faz sentido, porque o palpite foi 3, abaixo de 9.

Leia a fórmula como culpa. Quem tem a entrada grande participou mais do engano, e é mais corrigido. Com vários exemplos, usa-se a média das culpas.

Onde se erra: esquecer o `x`. O treino até anda, mas para o lugar errado.

## 20 A culpa da base

Mexer na base empurra todos os palpites juntos, para cima ou para baixo. A inclinação dela é o dobro da média das diferenças:

    diferenca = np.array([-2, -1, 0])
    (2 * diferenca).mean()      # -2.0

[desenho culpa_da_base] A base sobe ou desce a reta inteira. O peso a inclina.

Aqui o modelo está chutando baixo, em média, e a base precisa subir. É o que o sinal de menos da descida vai fazer.

Se os palpites estão certos em média, a base não tem culpa nenhuma, mesmo que cada um esteja errado. Aí quem conserta é o peso. Você pode pensar na base como um peso ligado a uma entrada que vale sempre 1: com `x = 1`, uma fórmula vira a outra.

Onde se erra: copiar e colar fórmulas parecidas. Na dúvida, compare com a medida.

## 21 Primeiro medir, depois andar

O gradiente diz para que lado descer a partir de onde você está. Quem anda em uma direção e só depois mede a outra está misturando dois lugares. A ordem certa, com qualquer número de parâmetros:

- calcular todos os gradientes
- só então mudar todos os parâmetros

[desenho medir_e_andar] As duas medidas saem do mesmo ponto.

Em Python, uma linha só já resolve, porque o lado direito é calculado inteiro antes de guardar:

    a, b = 1, 10
    a, b = a + b, a - b
    a, b                        # (11, -9)

Em duas linhas, a segunda usaria o `a` novo. Nas redes, isso fica separado em duas funções, uma que calcula os gradientes e outra que dá o passo. No PyTorch, são `backward()` e `step()`.

Onde se erra: o treino costuma funcionar mesmo com esse engano, só que pior. Por isso ele é difícil de notar.

## 22 O laço de treino

Todo treino, da reta ao GPT, repete os mesmos quatro passos.

[desenho laco] Prever, medir, achar os culpados e corrigir. E de novo.

Com dois pontos, o primeiro em `(0, 1)` e o segundo em `(1, 0)`:

    x, y = np.array([0, 1]), np.array([1, 0])
    p, b = 0.0, 0.0
    for passo in range(500):
        d = p * x + b - y
        p, b = p - 0.4 * (d * x).mean(), b - 0.4 * d.mean()
    print(p.round(2), b.round(2))       # -1.0 1.0

Ninguém contou ao programa qual era a reta. Ele a achou só diminuindo o erro, e com outros pontos o mesmo código acharia outra.

Para uma reta existe uma fórmula direta, sem laço. A descida é mais demorada, mas funciona também quando não há fórmula, como nas redes.

Onde se erra: fazer uma das contas fora do laço. Ele roda, mas em cima de números velhos.

## 23 A tabela deitada

Para prever, cada linha de `X` encontra os pesos, e sai um palpite por exemplo. Para o gradiente, é o contrário: cada coluna encontra as diferenças, e sai uma culpa por peso. O `.T` deita a tabela, trocando linhas por colunas. O nome é transposta:

    X = np.array([[1, 2], [3, 4], [5, 6]])
    X.T.shape                   # (2, 3)
    X.T[0]                      # [1 3 5]

[desenho ida_e_volta] Na ida, um resultado por exemplo. Na volta, um por peso.

Nas formas, fica assim:

| | Conta | Resultado |
| Ida | `(3, 2) @ (2,)` | `(3,)`, um por exemplo |
| Volta | `(2, 3) @ (3,)` | `(2,)`, um por peso |

O gradiente tem sempre a mesma forma dos pesos. É a melhor conferência que existe: se as formas não batem, a conta está errada.

Onde se erra: pôr `.T` até o erro sumir. Escreva as formas em um papel, e a conta certa aparece.

## 24 Conferir o gradiente

Escrever um gradiente à mão é fácil de errar, e o programa não reclama. Por isso se compara com a medida, mexendo em um peso de cada vez e deixando os outros quietos:

    f = lambda p: p[0] ** 2 + 10 * p[1]
    round(f([3.001, 5]) - f([2.999, 5]), 4)     # 0.012
    round(f([3, 5.001]) - f([3, 4.999]), 4)     # 0.02

[desenho um_por_vez] Para medir a culpa de um, só ele se mexe.

Divididas por 0.002, a distância entre os dois pontos, as medidas dão 6 e 10. São as inclinações certas: `2 * 3` e `10`.

Em inglês, isso é *gradient checking*. Faz-se uma vez, com poucos pesos, enquanto se escreve o código. Depois desliga-se, porque é lento.

Onde se erra: conferir em um ponto em que tudo é zero. Muitas contas erradas também dão zero lá.

## 25 Por que a escala importa

A taxa é uma só para todos os pesos. Se uma coluna tem números mil vezes maiores, o gradiente do peso dela também é enorme, e o passo passa do ponto. Com uma taxa pequena o bastante para ela, o outro peso quase não anda.

[desenho canion] Sem padronizar, o vale é um cânion, e a descida bate de parede em parede. Padronizado, vira uma tigela redonda.

Padronizar deixa as colunas do mesmo tamanho, e a mesma taxa serve para todas:

    X = np.array([[1, 100], [3, 500]])
    (X - X.mean(axis=0)) / X.std(axis=0)
    # [[-1. -1.]
    #  [ 1.  1.]]

Essa ideia volta dentro das redes, em que cada camada também arruma a escala dos números antes de passá-los adiante. É a normalização de camada, da seção 79.

Onde se erra: padronizar no treino e esquecer na hora de usar o modelo.

## 26 Ler a curva do erro

O desenho do erro a cada passo conta quase tudo sobre um treino.

[desenho curvas] Quatro treinos. Só o primeiro vai bem.

- desce depressa e depois fica plana: deu certo
- desce devagar, quase uma reta: a taxa está pequena
- sobe, ou pula para todo lado: a taxa está grande
- plana desde o começo: algo não está ligado, como um passo que não muda os pesos

O erro raramente chega a zero. Os dados têm um pouco de sorteio, que nenhum modelo adivinha, e esse resto se chama ruído. Se ele tem desvio 0.5, o melhor erro quadrático possível fica perto de 0.25:

    sorteio = np.random.default_rng(0)
    ruido = sorteio.normal(size=100_000) * 0.5
    (ruido ** 2).mean().round(2)    # 0.25

Um erro bem menor que o ruído é sinal de que o modelo decorou.

Onde se erra: treinar por horas sem olhar a curva, e descobrir no fim que ela parou nos primeiros minutos.
