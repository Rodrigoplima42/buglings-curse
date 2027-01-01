# NumPy

Um array faz a mesma conta com todos os números de uma vez, sem laço. É a peça que está por baixo do pandas e de quase tudo em dados com Python.

## 9 O array

Ele parece uma lista, com duas diferenças. A primeira: a conta vale para todos os itens.

    lista = [5, 7, 9]
    lista * 2                # [5, 7, 9, 5, 7, 9]

    notas = np.array([5, 7, 9])
    notas * 2                # [10 14 18]
    notas + 1                # [ 6  8 10]
    notas * notas            # [25 49 81]

[desenho conta_em_todos] Para a lista, "vezes 2" são duas cópias. Para o array, é o dobro de cada um.

A segunda: todos os itens têm o mesmo tipo. Por isso eles ficam lado a lado na memória, e as contas são feitas em código C. Com um milhão de números, um array costuma ser dezenas de vezes mais rápido que um `for`.

Na tela, o array sai sem vírgulas, e é assim que você o distingue de uma lista.

Onde se erra: esperar que o `+` junte dois arrays, como faz com listas. Ele soma item com item. Para juntar, use `np.concatenate([a, b])`.

## 10 Máscaras

Comparar um array dá outro array, de sim e não. Ele se chama *máscara*:

    precos = np.array([10, 20, 30])
    precos > 15              # [False  True  True]

Entre colchetes, a máscara escolhe: ficam só os itens do sim.

    precos[precos > 15]      # [20 30]

[desenho mascara] A pergunta gera a peneira. O array passa por ela, e sobram os sins.

A máscara precisa ter o mesmo tamanho do array que ela filtra.

Essa ideia volta o tempo todo no pandas, com tabelas no lugar de arrays.

Onde se erra: esquecer o array do lado de fora. `precos > 15` é a pergunta, e `precos[precos > 15]` é a resposta.

## 11 Perguntas ao array inteiro

Em uma soma, cada `True` vale 1, e cada `False`, 0. Então somar a máscara é contar os sins:

    idades = np.array([12, 35, 8, 61])
    adulto = idades >= 18
    adulto.sum()             # 2
    adulto.mean()            # 0.5
    adulto.any()             # True
    adulto.all()             # False

| Método | A pergunta |
| `sum()` | quantos sins? |
| `mean()` | que parte é sim? 0.25 quer dizer 25% |
| `any()` | há pelo menos um? |
| `all()` | são todos? |

O `mean` é o mais surpreendente: a média de zeros e uns é a parte dos uns.

O `any` e o `all` são bons para conferir dados. `(precos > 0).all()` diz se todos os preços fazem sentido.

Para juntar duas condições, use `&` (e) ou `|` (ou), com cada uma entre parênteses:

    ((idades >= 10) & (idades < 40)).sum()      # 2

Onde se erra: usar `len` na máscara. Ele conta todos os itens, sins e nãos.

## 12 Fatias

Uma fatia pega um pedaço seguido do array. O segundo número é onde parar, e ele não entra:

    v = np.array([10, 20, 30, 40, 50, 60])
    v[2:5]                   # [30 40 50]
    v[:3]                    # [10 20 30]
    v[-2:]                   # [50 60]
    v[::2]                   # [10 30 50]

[desenho fatia] As fatias cortam nos nós. Do nó 2 ao nó 5 há três gomos.

A quantidade de itens é a parada menos o começo: 5 - 2 = 3. E duas fatias encostadas não se repetem: `v[:5]` e `v[5:]` juntas dão o array inteiro.

Os números negativos contam do fim. Eles são úteis quando não se sabe o tamanho: `v[-7:]` são sempre os últimos sete.

Uma fatia que passa do fim não dá erro. Ela só vem menor, então vale conferir o tamanho.

Onde se erra: contar a partir de 1. O primeiro item está na posição 0.

## 13 O tipo do array

Todo array tem um `dtype`, o tipo de seus itens. O NumPy escolhe um em que caibam todos:

    np.array([1, 2]).dtype             # int64
    np.array([1, 2.5]).dtype           # float64
    np.array([True, False]).dtype      # bool

Depois de criado, o tipo não muda. Um número com vírgula, guardado em um array de inteiros, perde a parte depois da vírgula, sem aviso nenhum:

    pesos = np.array([1, 4, 12])
    pesos[1] = 4.99
    pesos                              # [ 1  4 12]

[desenho buraco_de_moeda] O array de inteiros só tem lugar para inteiros. O resto cai fora.

Há duas saídas: escolher o tipo ao criar, ou converter depois. O `astype` devolve um array novo:

    np.array([1, 4, 12], dtype=float)  # [ 1.  4. 12.]
    pesos.astype(float)                # [ 1.  4. 12.]

As contas não têm esse problema: dividir ou multiplicar por 1.1 já cria um array de números com vírgula.

Onde se erra: pensar que ele arredonda. 4.99 também vira 4.

## 14 Um `if` para o array inteiro

O `if` do Python decide uma vez só. O `np.where` decide para cada item. Ele recebe a pergunta, o que pôr no sim e o que pôr no não, nessa ordem:

    notas = np.array([8, 3, -1, 6])
    np.where(notas >= 6, "passou", "ficou")
    # ['passou' 'ficou' 'ficou' 'passou']

[desenho onde] Cada item faz a pergunta sozinho, e sai por um dos dois lados.

As respostas também podem ser arrays. Aqui, quem tem nota negativa fica com zero, e os outros ficam como estão:

    np.where(notas < 0, 0, notas)      # [8 3 0 6]

Para mais de duas respostas, o `np.select` recebe uma lista de perguntas e uma de respostas. Vale a primeira pergunta que der sim:

    p = np.array([50, 30, 10])
    np.select([p > 40, p > 20], ["caro", "médio"], default="barato")
    # ['caro' 'médio' 'barato']

Onde se erra: no limite. Com `> 20`, o próprio 20 fica no não. Decida sempre o que acontece com o valor exato do corte, e escolha entre `>` e `>=`.

## 15 Os eixos

Uma matriz é um array com linhas e colunas. O `shape` diz quantas há de cada, e essa é também a ordem dos eixos:

    chuva = np.array([
        [1, 2, 3],
        [4, 5, 6],
    ])
    chuva.shape              # (2, 3)
    chuva.sum(axis=0)        # [5 7 9]
    chuva.sum(axis=1)        # [ 6 15]
    chuva.sum()              # 21

O `axis` diz qual eixo *desaparece* na conta. Com `axis=0`, somem as 2 linhas e sobram 3 números. Com `axis=1`, somem as 3 colunas e sobram 2.

[desenho eixos] Amassar de cima para baixo deixa um número por coluna. De lado, um por linha.

Vale para `sum`, `mean`, `max`, `min`, `std` e muitas outras, e também no pandas.

Se ficar na dúvida, confira o tamanho do resultado. Se são 2 cidades, o total por cidade tem de ter 2 números.

Onde se erra: em uma matriz quadrada, as duas direções dão o mesmo tamanho, e esse aviso não existe.

## 16 Linha, coluna

Em uma matriz, os colchetes recebem a linha e a coluna, nesta ordem. Dois pontos sozinhos querem dizer "todas":

    m = np.array([
        [10, 11, 12],
        [20, 21, 22],
        [30, 31, 32],
    ])
    m[0, 2]                  # 12
    m[0]                     # [10 11 12]
    m[:, 2]                  # [12 22 32]
    m[1:, :2]
    # [[20 21]
    #  [30 31]]

[desenho endereco] A linha vem antes da coluna, como em "rua, número".

Cada parte aceita tudo o que já se viu: um número, uma fatia ou uma máscara. Estas são as linhas em que a coluna 1 passa de 20:

    m[m[:, 1] > 20]
    # [[20 21 22]
    #  [30 31 32]]

Ao pegar uma coluna, o resultado é um array comum, deitado.

Onde se erra: escrever `m[:][1]`. O `m[:]` é a matriz inteira, e depois o `[1]` pega a linha 1 dela, e não a coluna.

## 17 Mudar a forma

O `reshape` arruma os mesmos números em outra forma, na ordem em que estão:

    dias = np.arange(6)
    dias                     # [0 1 2 3 4 5]
    dias.reshape(2, 3)
    # [[0 1 2]
    #  [3 4 5]]

[desenho dobrar] Uma vara comprida, cortada em pedaços iguais e empilhada.

O `-1` quer dizer "calcule você". Ele pode aparecer uma vez só:

    dias.reshape(-1, 2).shape          # (3, 2)
    dias.reshape(4, 2)                 # ValueError

Dobrar os dados em semanas é um truque útil. Com `reshape(-1, 7)`, cada coluna passa a ser um dia da semana, e a média por dia sai com `mean(axis=0)`.

Não confunda com a transposta, `m.T`, que troca linhas por colunas. Os dois podem dar o mesmo tamanho, mas com os números em outros lugares.

Onde se erra: no `reshape(-1, 7)` com 15 dias. Se não dá conta exata, é erro.

## 18 O valor e a posição

Muitas contas do NumPy têm uma irmã que começa com `arg` e devolve posições:

| Valor | Posição | O que diz |
| `max` | `argmax` | onde está o maior |
| `min` | `argmin` | onde está o menor |
| `sort` | `argsort` | a ordem em que os itens deveriam ficar |

Com a posição, dá para consultar outra lista que esteja na mesma ordem. É assim que se responde "quem", "quando" e "onde":

    corredores = ["Ana", "Davi", "Bia"]
    tempos = np.array([58, 51, 55])
    tempos.min()                       # 51
    corredores[tempos.argmin()]        # 'Davi'

[desenho valor_e_posicao] O `min` lê o gomo. O `argmin` lê o número embaixo dele.

Com empate, vale o primeiro. Para todas as posições em que algo acontece:

    np.flatnonzero(tempos > 52)        # [0 2]

Onde se erra: ordenar só um dos dois. Se os tempos mudam de ordem e os nomes não, as posições deixam de combinar.

## 19 Janela e cópia

Para ser rápido, o NumPy evita copiar. Uma fatia só aponta para um pedaço do array que já existe, e uma mudança aparece nos dois:

    a = np.array([1, 2, 3, 4])
    b = a[1:3]
    b[0] = 99
    a                        # [ 1 99  3  4]

[desenho janela] A fatia é uma janela para o mesmo array. O `copy` faz outro.

Para mexer sem estragar o original, peça uma cópia com `a[1:3].copy()`.

Já uma máscara sempre devolve um array novo, e as contas também. O que altera no lugar são as atribuições: `b[0] = ...`, `b += ...` e `b.sort()`.

Nas listas do Python é diferente: a fatia de uma lista é sempre uma cópia. O pandas 3 também evita essa surpresa: nele, o que sai de uma tabela se comporta sempre como uma cópia.

Onde se erra: receber um array em uma função e usar `+=` nele. Quem chamou vê o próprio array mudado.

## 20 Broadcasting

Quando dois arrays têm formas diferentes, o NumPy tenta esticar o menor. Isso se chama *broadcasting*. Um número só combina com qualquer coisa, e é por isso que `matriz * 2` funciona.

Para o resto, ele compara as formas a partir do fim. Cada par precisa ser igual ou ter um 1, que é o que estica:

| Formas | Combina? |
| `(2, 3)` e `(3,)` | sim: a linha de 3 se repete nas 2 linhas |
| `(2, 3)` e `(2, 1)` | sim: a coluna de 2 se repete nas 3 colunas |
| `(2, 3)` e `(2,)` | não: 3 é diferente de 2 |

Isso aparece ao comparar cada linha com a sua própria média. A média por linha tem forma `(2,)`, e não combina:

    m = np.array([[1, 2, 3], [10, 20, 60]])
    m - m.mean(axis=1)       # ValueError

Com `keepdims=True`, ela fica em pé, com forma `(2, 1)`:

    medias = m.mean(axis=1, keepdims=True)
    m - medias
    # [[ -1.   0.   1.]
    #  [-20. -10.  30.]]

[desenho esticar] Em pé, cada média se estica pela linha a que pertence.

Para a média de cada coluna não é preciso nada disso: `mean(axis=0)` tem forma `(3,)`, que já combina.

Onde se erra: com uma matriz quadrada, a forma errada também combina, e a conta sai errada sem aviso.

## 21 Ordenar

Há duas formas parecidas, com efeitos diferentes:

    v = np.array([30, 10, 20])
    np.sort(v)               # [10 20 30]
    v                        # [30 10 20]
    v.sort()
    v                        # [10 20 30]

O `np.sort` devolve um array novo. O `v.sort()` põe o próprio `v` em ordem e devolve `None`.

Os dois vão do menor para o maior. Para o contrário, vire o resultado com uma fatia de passo -1:

    np.sort(v)[::-1]         # [30 20 10]

Para ordenar uma coisa pela outra, use o `argsort`, que devolve posições:

    nomes = np.array(["uva", "manga", "caju"])
    caixas = np.array([7, 12, 20])
    ordem = np.argsort(caixas)[::-1]
    ordem                    # [2 1 0]
    nomes[ordem]             # ['caju' 'manga' 'uva']

Para isso, `nomes` precisa ser um array, porque uma lista não aceita várias posições de uma vez.

Onde se erra: escrever `v = v.sort()`. O `v` passa a valer `None`.

## 22 O `nan`

O `nan` marca um dado que falta em um array de números. Qualquer conta com ele dá `nan`:

    t = np.array([20, np.nan, 24])
    t.mean()                 # nan
    np.nan + 1               # nan
    np.nan == np.nan         # False

Como não se sabe quanto ele vale, também não dá para dizer que dois deles são iguais. Para procurar os vazios, use `np.isnan`:

    np.isnan(t).sum()        # 1
    t[~np.isnan(t)]          # [20. 24.]

[desenho contagio] Um só vazio estraga a soma. As contas que começam com `nan` pulam por cima dele.

Há versões das contas que ignoram os vazios: `nansum`, `nanmean`, `nanmax`, `nanmin` e `nanmedian`.

    np.nanmean(t)            # 22.0

O `nan` é um número com vírgula. Um array de inteiros que recebe um vazio vira `float`, e é por isso que idades aparecem às vezes como 34.0.

O pandas faz o contrário do NumPy: nele, `mean` e `sum` já ignoram os vazios.

Onde se erra: comparar com `==`. O teste `t == np.nan` nunca acha nada.
