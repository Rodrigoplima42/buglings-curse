# Um mini GPS

Seis peças pequenas, feitas com o que já apareceu, que juntas acham o caminho mais rápido em uma cidade.

## 95 Um projeto em seis partes

Este capítulo monta um GPS que acha o caminho mais rápido na cidade. O mapa é um texto, com uma rua por linha:

    linha = "Casa - Praça: 4"
    ligacao, minutos = linha.split(": ")
    a, b = ligacao.split(" - ")
    a, b, int(minutos)     # ('Casa', 'Praça', 4)

[desenho cidade] O mapa que as próximas seções usam, com os minutos de cada rua.

Cada seção daqui em diante é uma peça, e cada peça usa algo que você já viu:

- ler o mapa: grafos e dicionários
- sugerir lugares: busca binária
- corrigir a digitação: distância de edição
- achar o caminho: Dijkstra
- desviar de ruas fechadas: grafos
- juntar tudo

Programas grandes se fazem assim: peças pequenas, que podem ser testadas sozinhas.

O dicionário de dicionários responde na hora a "quanto tempo da Casa à Praça?":

    ruas = {"Casa": {"Praça": 4}, "Praça": {"Casa": 4}}
    ruas["Casa"]["Praça"]     # 4

Separar os dados do código também é importante. O mapa é um texto: para usar outra cidade, basta trocar o texto.

Onde se erra: esquecer o `int`. O "4" lido do texto não é um número, e somar os tempos juntaria "4" com "2" em "42".

## 96 Completar enquanto se digita

Quando a pessoa digita "Pra", o GPS sugere "Praia" e "Praça". Os nomes estão em ordem, então os que começam igual ficam juntos. O `bisect_left` acha onde eles começam, e dali em diante é só pegar enquanto o começo for o mesmo.

    from bisect import bisect_left

    lugares = ["Casa", "Escola", "Porto", "Praia", "Praça"]
    bisect_left(lugares, "Pra")          # 3
    lugares[3].startswith("Pra")         # True

[desenho sugerir] Um corte acha o começo. Depois, é só andar.

Com 3 mil ruas, testar todas a cada letra ainda é rápido. Com os milhões de lugares de um país, não. A busca binária acha o começo em uns 20 passos, e depois o custo é só o dos achados.

| jeito | custo |
| testar todos | O(n) a cada letra digitada |
| lista em ordem | O(log n + achados) |

Buscadores usam também uma árvore de letras, a trie: cada nó é uma letra, e descer por "P", "r", "a" leva direto ao galho com todas as sugestões.

Você notou que "Praia" veio antes de "Praça"? O Python compara pelo código da letra, e o do "ç" é maior que o do "i". Para uma ordem alfabética de verdade, em português, é preciso uma chave de ordenação que troque "ç" por "c".

Onde se erra: a ordem das condições. Primeiro se confere se a lista não acabou, e só depois se olha o nome. Do contrário, o fim da lista daria `IndexError`.

## 97 Economizar memória na tabela

A pessoa digitou "Escloa". O GPS deve entender "Escola", o lugar com o nome mais parecido. É o `min` com a distância de edição no `key`.

[desenho quis_dizer] A menor distância ganha.

A tabela da seção 94 pode ser guardada em duas linhas só: a anterior e a atual. Para calcular uma linha, só a de cima importa.

| o que se guarda | memória |
| tabela inteira | O(a × b) |
| duas linhas | O(b) |

É uma economia comum em programação dinâmica. O preço é não poder voltar pela tabela para saber quais foram as mudanças.

Outro detalhe: uma comparação vale `True` ou `False`, e o Python soma isso como 1 ou 0. Então, trocar uma letra por outra igual não custa nada:

    3 + ("a" != "a")     # 3
    3 + ("a" != "b")     # 4

Um GPS de verdade só sugere quando a distância é pequena. Para "xyz", o mais parecido não tem nada a ver, e seria melhor dizer que não achou.

Onde se erra: comparar maiúsculas com minúsculas. "escola" e "Escola" ficam a 1 de distância. É melhor passar os dois para minúsculas antes.

## 98 Guardar de onde veio

Agora o Dijkstra devolve também por onde ir. Como o ratinho do labirinto, ele anota de onde veio cada lugar. No fim, volta do destino até a partida, e por isso o caminho sai de trás para a frente e precisa ser virado.

Anotar o caminho inteiro para cada lugar gastaria muita memória: seriam listas quase iguais. Basta anotar o último passo. O resto se descobre voltando.

[desenho rota] As setas dizem de onde se veio. Lidas ao contrário, são a rota.

O caminho direto da Casa à Praça leva 4 minutos. Pela Escola, 2 + 1 = 3. O GPS descobre sozinho que o desvio compensa, porque troca a anotação quando acha algo melhor.

A busca para quando o destino sai da fila. Nesse momento, nenhum outro caminho pode ser mais curto, porque a fila entrega sempre o menor tempo.

Mapas de verdade têm milhões de cruzamentos. Para não olhar para o lado errado, eles dão preferência a quem está na direção do destino. É o algoritmo A*, "A estrela": um Dijkstra com um palpite.

Onde se erra: trocar o tempo e esquecer de trocar de onde se veio. O tempo sai certo, e o caminho mostrado, não.

## 99 Mudar os dados, e não o algoritmo

Há obras na cidade, e algumas ruas estão fechadas. Uma rua fechada vale nos dois sentidos: fechar da Escola à Praça também fecha da Praça à Escola.

[desenho fechada] Sem essa rua, o melhor caminho é outro.

Havia dois caminhos: ensinar o Dijkstra a pular ruas fechadas, ou entregar a ele um mapa sem elas. O segundo é melhor: a função que já funciona continua igual, e a novidade fica em uma peça à parte, fácil de testar.

A mesma ideia resolve outros pedidos:

| o pedido | o mapa que se entrega |
| evitar pedágio | um mapa sem as ruas com pedágio |
| hora do rush | um mapa com os minutos maiores |
| ir a pé | um mapa com calçadas |

A peça nova devolve outro mapa e não mexe no original. Quando a obra terminar, o mapa completo ainda está lá.

Com muitas ruas fechadas, seria melhor receber um conjunto, para o `in` não olhar a lista toda.

Onde se erra: apagar chaves de um dicionário enquanto ele é percorrido. O Python para com `RuntimeError`. Montar um novo evita o problema.

## 100 O que você construiu

A última peça une as outras: corrige os nomes digitados, tira as ruas fechadas, acha a rota e escreve as instruções.

[desenho gps] Cada máquina recebe o que a anterior entregou.

Este GPS usa quase tudo o que você viu: dicionários, conjuntos, filas de prioridade, grafos, programação dinâmica. E nenhuma função dele precisa de mais de umas 15 linhas.

Quando aparecer um problema novo, estas perguntas ajudam:

| a pergunta | o que ela lembra |
| Está em ordem? Vale a pena ordenar? | busca binária, duas pontas |
| Pergunto a mesma coisa muitas vezes? | dicionário, conjunto |
| Preciso do menor ou do maior sempre? | heap |
| Há coisas ligadas entre si? | grafo |
| Repito a mesma conta? | guardar em uma tabela |

E, antes de tudo: funciona com a solução mais simples? Muitas vezes o simples já é rápido o bastante. Meça primeiro, e melhore só o que for lento.

Para continuar: ponha a sua cidade no mapa, faça uma versão que evita ruas com ladeira ou mostre as três melhores rotas em vez de uma.

Onde se erra: tentar escrever tudo de uma vez. As peças foram testadas uma a uma. Se o conjunto falha, você sabe que o defeito está na ligação entre elas.
