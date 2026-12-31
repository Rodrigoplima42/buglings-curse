# Grafos

Pontos e ligações: amizades, labirintos, mapas e tarefas. E as buscas que andam por eles sem se perder.

## 79 Grafos

Um grafo é um conjunto de pontos e de ligações entre eles. O jeito mais prático de guardá-lo é um dicionário que diz, para cada ponto, a lista de vizinhos.

    amigos = {
        "Ana": ["Rui", "Bia"],
        "Rui": ["Ana"],
        "Bia": ["Ana", "Leo"],
        "Leo": ["Bia"],
    }
    amigos["Bia"]     # ['Ana', 'Leo']

[desenho amizades] Cada amizade aparece duas vezes, uma de cada lado.

Pontos e ligações descrevem uma quantidade enorme de coisas:

| pontos | ligações |
| cidades | estradas |
| pessoas | amizades |
| páginas da web | links |
| tarefas | "esta vem antes daquela" |

Uma árvore é um grafo sem voltas. Uma lista ligada também é.

Há ligações de mão dupla, como a amizade, e de mão única, como seguir alguém em uma rede social. Nas de mão única, anota-se só um lado.

O outro jeito de guardar é uma tabela com todos contra todos. Ela responde na hora se dois pontos estão ligados, mas ocupa n² casas. Em uma rede com um milhão de pessoas, isso não cabe em lugar nenhum. A lista de vizinhos só ocupa o que existe.

Onde se erra: um ponto sem nenhuma ligação não aparece no dicionário. Se ele importa, precisa ser acrescentado à parte.

## 80 Percorrer um grafo

A Ana conta uma fofoca aos amigos, que contam aos amigos deles, e assim por diante. Quem fica sabendo?

[desenho fofoca] A fofoca alcança todos do primeiro grupo, e ninguém do segundo.

Em uma árvore, descendo sempre, ninguém é visitado duas vezes. Em um grafo há voltas: Ana conhece Rui, que conhece Ana. Por isso é obrigatório anotar quem já foi visitado.

A receita serve para quase tudo:

- comece com um ponto na lista de espera
- enquanto houver alguém esperando, tire um
- ponha na espera os vizinhos dele que ainda não foram vistos

O custo é O(pontos + ligações): cada ponto entra na espera uma vez, e cada ligação é olhada uma vez de cada lado.

Este grafo tem duas partes que não se falam. Cada uma se chama componente. É assim que uma rede social sabe que dois grupos não têm nenhum conhecido em comum.

Onde se erra: anotar só na hora de tirar da espera. Até lá, a mesma pessoa pode entrar várias vezes, e o trabalho cresce.

## 81 Busca em largura

O ratinho começa no alto, à esquerda, e quer o queijo. Para achar o menor caminho, ele olha todos os lugares a 1 passo, depois todos a 2, e assim por diante.

[desenho onda] O número diz a quantos passos cada lugar está. O queijo está a 14.

Jogue uma pedra na água: a onda chega primeiro ao que está perto. A busca em largura anda assim. Por isso, a primeira vez que ela chega a um lugar é sempre pelo menor caminho.

Quem faz a onda é a fila. O primeiro a entrar é o primeiro a sair:

    from collections import deque

    fila = deque(["Ana", "Rui"])
    fila.append("Bia")
    fila.popleft()     # 'Ana'

Troque a fila por uma pilha, e a busca vira outra: a busca em profundidade, que segue um corredor até o fim antes de tentar o próximo. Ela também acha uma saída, mas não garante que seja a mais perto.

Um dicionário que diz de onde se chegou a cada lugar faz dois trabalhos. Ele evita que o ratinho ande em círculos, porque um lugar que já está lá não entra de novo. E ele guarda o caminho: do queijo, dá para voltar de lugar em lugar até o começo.

A mesma busca serve para tudo o que é feito de lugares e ligações: a rota com menos paradas no metrô ou quantos amigos separam duas pessoas.

Onde se erra: marcar o lugar só quando ele sai da fila. Até lá, os vizinhos põem o mesmo lugar na fila várias vezes, e o trabalho cresce.

## 82 Seis graus de separação

A quantas amizades de distância cada pessoa está da Ana? Os amigos dela estão a 1. Os amigos deles, a 2.

[desenho graus] Cada pessoa está uma amizade mais longe do que quem a apresentou.

Existe a ideia de que duas pessoas quaisquer do mundo estão ligadas por umas seis amizades. Em redes sociais, a média medida é ainda menor, entre 3 e 5.

A razão é o crescimento rápido. Se cada um tem 100 amigos diferentes:

| distância | pessoas |
| 1 | 100 |
| 2 | 10.000 |
| 3 | 1 milhão |
| 4 | 100 milhões |

Um dicionário com a distância de cada um faz dois papéis: guarda a resposta e marca quem já foi visitado. Não é preciso um conjunto à parte.

Isso só vale quando todas as ligações custam o mesmo. Se uma estrada tem 5 km e outra tem 80, a menor quantidade de estradas não é o caminho mais curto. Para esse caso existe o algoritmo de Dijkstra, da seção 86.

Onde se erra: usar uma pilha no lugar da fila. As pessoas seriam visitadas do mesmo jeito, mas com distâncias maiores que as verdadeiras.

## 83 Um grafo disfarçado

Terras vizinhas formam uma ilha só. Quantas ilhas há em um mapa? Passe por todas as casas. Ao achar uma terra nova, conte uma ilha e visite o resto dela.

[desenho ilhas] Três ilhas. Cada cor é uma visita.

Um mapa em quadradinhos é um grafo: cada casa é um ponto, e os vizinhos são as casas ao lado. Não é preciso montar um dicionário, porque dá para calcular os vizinhos na hora:

| vizinho | onde está |
| cima | `(linha - 1, coluna)` |
| direita | `(linha, coluna + 1)` |
| baixo | `(linha + 1, coluna)` |
| esquerda | `(linha, coluna - 1)` |

Espalhar-se a partir de um ponto se chama flood fill, "encher como água". É o balde de tinta dos programas de desenho, e é o que abre várias casas de uma vez no campo minado.

Contar ilhas é contar os componentes da seção 80.

Se há água em toda a volta, ela serve de parede. Sem isso, é preciso conferir se a casa não saiu do mapa.

Onde se erra: em mapas grandes, a recursão pode ir fundo demais e dar `RecursionError`. Aí se troca a recursão por uma pilha, com o mesmo resultado.

## 84 Grafos de duas cores

Algumas pessoas não podem ficar no mesmo time. Dá para dividir todas em dois? Ponha a primeira no time 1, os rivais dela no time 2, os rivais deles no 1. Se dois rivais caírem no mesmo time, não dá.

Um grafo que se divide assim se chama bipartido. A regra é curiosa: dá para dividir sempre que não existe uma volta com número ímpar de pontos. Um triângulo não dá. Um quadrado dá.

[desenho duas_cores] No quadrado, as cores se alternam. No triângulo, sobra um.

Muitos problemas têm essa forma: alunos e cursos, motoristas e corridas, pessoas e vagas. As ligações sempre vão de um grupo para o outro.

E com três cores? O problema muda completamente: ninguém conhece um algoritmo rápido que funcione sempre. É um dos exemplos mais famosos de como uma pequena mudança na pergunta torna tudo difícil.

O laço de fora existe porque o grafo pode ter partes separadas. Cada parte começa com um time 1 próprio.

Onde se erra: começar por uma pessoa só. As partes que ela não alcança nunca são conferidas.

## 85 Ordenação topológica

Para fazer um bolo, cada tarefa espera outras terminarem. Comece pelas que não esperam ninguém. Quando uma termina, as que dependiam dela esperam uma a menos. Quem chega a zero está liberada.

[desenho bolo] O número diz quantas tarefas ainda faltam antes dela.

O nome assusta, mas a ideia é a de uma lista de afazeres com dependências:

- as matérias da faculdade e os pré-requisitos
- os pacotes que um programa precisa instalar antes de outro
- as células de uma planilha que dependem de outras células

Pode haver mais de uma ordem certa. Tanto faz untar antes ou depois de misturar.

E se duas tarefas esperam uma pela outra? Nenhuma chega a zero, e as duas ficam de fora. Por isso se comparam os tamanhos no fim: se faltou alguém, há um círculo, e o plano é impossível. É o que a planilha chama de "referência circular".

O custo é O(tarefas + dependências).

Onde se erra: liberar a tarefa na primeira dependência que termina. O bolo iria para o forno sem a forma estar untada.

## 86 O algoritmo de Dijkstra

Agora cada estrada tem um tempo, e o caminho com menos estradas pode não ser o mais rápido. O algoritmo atende sempre o lugar mais perto do início. Para cada vizinho, vê se passar por ali é melhor do que o que já se sabia.

É a busca em largura com uma fila de prioridade no lugar da fila comum. Em vez de "quem chegou primeiro", sai "quem está mais perto".

[desenho dijkstra] Direto, são 5. Por C, são 3: a anotação de B é trocada.

Por que dá certo? Quando o lugar mais próximo é atendido, não pode existir um atalho escondido: qualquer outro caminho passaria por um lugar mais longe.

Isso só vale se nenhum tempo for negativo. Se uma estrada devolvesse minutos, a garantia cairia.

O mesmo lugar pode entrar na fila mais de uma vez, com tempos diferentes. Ao tirar uma versão velha, basta ignorá-la.

O holandês Edsger Dijkstra contou que inventou este algoritmo em 20 minutos, em 1956, tomando café com a noiva, sem papel nem lápis.

Os aplicativos de mapas usam versões aceleradas dele. É o que você vai fazer no projeto final.

Onde se erra: parar assim que o destino entra na fila. Só vale quando ele sai dela.

## 87 União e busca

Quantos grupos de amigos sobram depois de várias apresentações? Cada pessoa aponta para um chefe. Quem aponta para si mesmo é o chefe do grupo. Quando duas pessoas se conhecem, o chefe de um passa a apontar para o chefe do outro.

Esta estrutura responde muito rápido a uma pergunta: "estes dois estão no mesmo grupo?". Basta ver se têm o mesmo chefe.

    chefe = [1, 3, 3, 3]

    def achar(pessoa):
        while chefe[pessoa] != pessoa:
            pessoa = chefe[pessoa]
        return pessoa

    achar(0)     # 3
    achar(2)     # 3

[desenho chefes] De 0, sobe-se até o 3. De 2, também: é o mesmo grupo.

A busca em largura também responde, mas precisa percorrer o grafo de novo a cada ligação nova. Aqui, juntar é mudar um número.

Do jeito que está, as setas podem formar uma fila comprida. Dois ajustes resolvem: pendurar sempre o grupo menor no maior e, ao procurar o chefe, apontar todos do caminho direto para ele. Com isso, o custo fica quase constante.

Serve para ligar cidades com o mínimo de cabos: ordene os cabos por preço e use só os que unem dois grupos diferentes. É o algoritmo de Kruskal.

Onde se erra: comparar `chefe[a]` com `chefe[b]`. Eles podem ser só intermediários, e não o chefe final.
