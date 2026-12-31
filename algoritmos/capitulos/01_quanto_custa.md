# Quanto custa um algoritmo

Antes de deixar um programa mais rápido, é preciso saber medir. Aqui se contam passos, e se vê como eles crescem quando a lista cresce.

## 1 Contar passos em vez de segundos

Em uma festa, cada pessoa aperta a mão de todas as outras, uma vez só. Quantos apertos são?

    def apertos(pessoas):
        total = 0
        for a in range(pessoas):
            for b in range(a + 1, pessoas):
                total += 1
        return total

    apertos(4)      # 6
    apertos(40)     # 780
    apertos(400)    # 79800

[desenho apertos] Com o dobro de gente, os apertos ficam perto do quádruplo.

E quanto tempo isso leva? Depende do computador e do que mais está aberto nele. Por isso, quem estuda algoritmos conta passos, que são sempre os mesmos. Nesta apostila, um passo é uma linha executada dentro de uma função.

Veja uma função que percorre uma lista uma vez:

    def soma(numeros):
        total = 0
        for n in numeros:
            total += n
        return total

Com 10 números, são uns 20 passos. Com 1.000, uns 2.000. A lista cresce 10 vezes, e o trabalho também cresce 10 vezes. Esse jeito de crescer se chama O(n), que se lê "ó de ene".

Com um laço dentro do outro, cada item passa por todos os outros:

| itens | um laço | laço dentro de laço |
| 10 | 10 | 100 |
| 100 | 100 | 10.000 |
| 1.000 | 1.000 | 1.000.000 |

Isso é O(n²): 10 vezes mais itens, 100 vezes mais trabalho.

Onde se erra: cortar o trabalho pela metade ajuda, mas não muda o jeito de crescer. Metade de n² ainda é O(n²): com 10 vezes mais itens, continuam sendo 100 vezes mais passos.

## 2 O melhor e o pior caso

O mesmo programa pode ser rápido ou lento, dependendo do que recebe. Ao procurar um nome em uma lista de 1.000:

| onde está o nome | quantas olhadas | que caso é |
| está no começo | 1 olhada | o melhor caso |
| está no fim | 1.000 olhadas | o pior caso |
| não está | 1.000 olhadas | também o pior |

[desenho melhor_pior] O ratinho olha uma caixa por vez, e para quando acha o que procura.

Quem estuda algoritmos olha mais para o pior caso, porque é uma garantia: nunca vai ser mais lento que aquilo. Por isso se diz que essa procura é O(n).

Parar cedo não melhora o pior caso, mas é de graça, e na prática ajuda muito.

O `any` do Python já para sozinho no primeiro que serve:

    any(idade >= 18 for idade in [12, 30, 15])    # True

O 15 nem foi olhado.

Onde se erra: devolver `False` dentro do laço, no primeiro que não serve. Para dizer que não há nenhum, é preciso ter olhado todos.

## 3 Tempo constante

Quanto é 1 + 2 + 3 e assim por diante, até n? Um laço soma um por um. Mas há uma conta que responde de uma vez: junte as pontas.

[desenho pontas_somam] De 1 a 6 são três pares, e todos dão 7: 6 × 7 dividido por 2.

    n = 1_000_000
    n * (n + 1) // 2     # 500000500000

Quando o número de passos não depende do tamanho da entrada, o custo é O(1), que se chama tempo constante. Não quer dizer um passo só: podem ser 5 ou 20, desde que sejam sempre os mesmos.

São O(1) em Python:

| operação | o que faz |
| `lista[500]` | ir a uma posição |
| `lista.append(7)` | pôr no fim |
| `len(lista)` | o tamanho já fica guardado |
| `dicionario["ana"]` | ir a uma chave |

Nem sempre existe uma conta que troque o laço. Vale a pena procurar quando os números seguem um padrão, como aqui.

Onde se erra: trocar `//` por `/`. A conta até 6 devolveria `21.0`, um número com vírgula. E, com números enormes, ele perde precisão.

## 4 Laços escondidos

Este código parece ter um laço só, mas tem dois:

    alunos = ["Ana", "Rui", "Bia"]
    aprovados = ["Bia", "Leo", "Ana"]
    for aluno in alunos:
        if aluno in aprovados:      # percorre a lista aprovados
            print(aluno)

    # Ana
    # Bia

[desenho laco_escondido] Cada volta do laço de fora esconde uma passada inteira por outra lista.

Várias coisas do Python percorrem a lista inteira por baixo dos panos:

- `max(lista)`, `min(lista)` e `sum(lista)`
- `x in lista`, `lista.index(x)` e `lista.count(x)`
- `lista[1:]`, que copia, e `sorted(lista)`, que ordena

Uma vez só, não há problema. Dentro de um laço, cada uma delas transforma O(n) em O(n²).

O remédio é fazer a conta uma vez só, antes do laço, e guardar o resultado. Se a maior nota da turma não muda, basta achá-la uma vez.

Onde se erra: tirar do laço algo que muda a cada volta. Antes de mover uma linha, veja se tudo o que ela usa fica igual do começo ao fim.

## 5 O que custa mexer em uma lista

Uma lista do Python guarda os itens lado a lado na memória, como cadeiras numeradas. Por isso ir a uma posição é imediato. O preço aparece quando se mexe no meio: os que vêm depois precisam mudar de cadeira.

| operação | custo |
| `lista.append(x)` | O(1) |
| `lista.pop()` | O(1) |
| `lista.insert(0, x)` | O(n): todos andam |
| `lista.pop(0)` | O(n): todos andam |
| `lista.remove(x)` | O(n): procura e depois puxa |

[desenho empurrar] Para abrir lugar no começo, todos andam uma casa. No fim, ninguém se mexe.

Se você precisa mexer nas duas pontas, há o `deque`, da seção 44.

Para inverter uma lista, não a monte pondo cada item no começo. No dia a dia, `lista[::-1]` já devolve a lista invertida.

Onde se erra: chamar `insert(0, x)` dentro de um laço. Com 10 itens ninguém percebe, e com 100 mil o programa parece travado.

## 6 O logaritmo sem susto

"Quantas vezes dá para dividir n por 2 até chegar a 1?" Essa pergunta tem um nome: logaritmo, ou log n. É só isso.

O que ele tem de especial é crescer muito devagar:

| n | divisões |
| 8 | 3 |
| 1.000 | 9 |
| 1.000.000 | 19 |
| 1.000.000.000 | 29 |

[desenho metades] Dezesseis folhas, quatro cortes.

Mil vezes mais itens custam só 10 divisões a mais. Um algoritmo que joga fora metade do problema a cada passo é O(log n), e é quase tão bom quanto O(1).

A conta também funciona ao contrário: dobrando 1 a cada passo, em 20 passos você passa de um milhão. É por isso que uma folha dobrada 42 vezes, se fosse possível, chegaria à Lua.

Onde se erra: achar que tirar uma quantidade fixa, como 100 por vez, dá no mesmo. Isso ainda é O(n), só que com passos maiores.

## 7 Somar é diferente de multiplicar

Qual é a maior diferença entre dois números de uma lista? Comparar todos com todos é um laço dentro do outro. Mas a maior diferença é sempre entre o maior e o menor, e para achar os dois basta passar pela lista.

Dois laços podem estar um depois do outro ou um dentro do outro. A diferença é enorme:

    voltas = 0
    for a in range(1000):
        voltas += 1
    for b in range(1000):
        voltas += 1
    voltas     # 2000

    voltas = 0
    for a in range(1000):
        for b in range(1000):
            voltas += 1
    voltas     # 1000000

[desenho somar_multiplicar] Um laço depois do outro é uma fileira. Um dentro do outro é um quadro inteiro.

São 2 mil voltas contra 1 milhão.

Na notação O, as constantes são deixadas de lado: 2n, 3n e 10n são todos O(n), porque crescem do mesmo jeito. O que decide é a parte que mais cresce, então n² + n é só O(n²).

Onde se erra: contar laços sem olhar onde estão. Três laços seguidos ainda são O(n).

## 8 A tabela que vale a pena decorar

Do mais rápido para o mais lento, com quantos passos cada um dá:

| custo | n = 10 | n = 1.000 | n = 1.000.000 |
| O(1) | 1 | 1 | 1 |
| O(log n) | 3 | 10 | 20 |
| O(n) | 10 | 1.000 | 1 milhão |
| O(n log n) | 33 | 10.000 | 20 milhões |
| O(n²) | 100 | 1 milhão | 1 trilhão |

[desenho curvas] A distância entre as curvas só aumenta. É o que decide quando a lista é grande.

Um computador faz uns 10 milhões de passos de Python por segundo. O(n²) com um milhão de itens levaria mais de um dia; O(n log n), dois segundos.

Dá para descobrir o custo sem ler o código. Meça os passos com uma lista e depois com outra 10 vezes maior: se quase não mudam, é O(log n), se são uns 10 vezes mais, O(n), e uns 100 vezes mais, O(n²). É o que se faz na prática quando o código é grande demais para ler. Uma medida só não diz nada: é preciso ver como cresce.

Onde se erra: decidir por uma lista pequena. Com 10 itens, tudo é rápido, e um O(n²) simples pode até ganhar de um O(n log n) mais complicado.
