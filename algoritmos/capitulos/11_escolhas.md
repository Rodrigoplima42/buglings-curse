# Escolhas gulosas e programação dinâmica

Quando escolher o melhor de agora basta, e quando é preciso guardar em uma tabela as respostas menores.

## 88 Algoritmos gulosos

Para dar o troco com poucas moedas, use sempre a maior que couber, quantas vezes ela couber.

[desenho troco] Oitenta centavos: 50, 25 e 5.

Um algoritmo guloso faz a escolha que parece melhor agora e nunca volta atrás. É o contrário do ratinho da seção 69, que testava caminhos e desfazia. É simples e rápido, mas nem sempre dá a melhor resposta.

Com as moedas brasileiras, ele sempre acerta. É o que um caixa de padaria faz sem pensar.

Mas isso depende das moedas. Se existissem moedas de 1, 3 e 4, o troco de 6 sairia 4 + 1 + 1, com três moedas, quando 3 + 3 usa duas.

Por isso, com um guloso, é preciso ter um motivo para acreditar que ele dá certo, e não só alguns testes que passaram. Na seção 91 há um jeito que funciona com quaisquer moedas.

Onde se erra: esquecer que a ordem das moedas faz parte do algoritmo. Da menor para a maior, ele daria tudo em moedas de 5.

## 89 Qual gula funciona?

Uma sala recebeu vários pedidos de reunião, com início e fim. Quantas cabem sem se sobrepor?

[desenho reunioes] Escolher a que termina primeiro deixa mais tempo livre.

Há várias escolhas que parecem boas, e quase todas falham:

| a escolha | o que acontece |
| a que começa primeiro | pode durar o dia todo |
| a mais curta | pode atrapalhar duas outras |
| a que termina primeiro | funciona sempre |

Por que a última dá certo? Pense na melhor solução possível. Troque a primeira reunião dela pela que termina mais cedo de todas. Nenhuma outra é atrapalhada, porque a sala ficou livre até antes. Então sempre existe uma solução ótima que começa com a nossa escolha.

Esse tipo de raciocínio, "trocar e mostrar que não piora", é o jeito mais comum de provar que um guloso está certo.

O custo é o da ordenação, O(n log n). Depois, uma passada resolve.

Onde se erra: testar com dois ou três exemplos e concluir que está certo. Os gulosos errados acertam a maioria dos casos. Para derrubá-los, é preciso procurar o exemplo malvado.

## 90 Programação dinâmica

Você sobe uma escada de 1 em 1 ou de 2 em 2 degraus. De quantos jeitos dá para chegar ao degrau n? O último passo veio do degrau n - 1 ou do n - 2. Então, os jeitos de chegar ao n são os do n - 1 mais os do n - 2.

[desenho escada] Ao degrau 4 se chega do 3 ou do 2: 3 + 2 dá 5 jeitos.

O nome é estranho e não ajuda: quem o criou escolheu algo que soasse importante. A ideia é simples:

- descubra como a resposta depende de respostas menores
- comece pelas menores e anote cada uma em uma tabela
- use as anotadas para calcular a próxima

É a mesma economia do Fibonacci com memória, só que ao contrário. Lá, a função partia do grande e guardava o que ia descobrindo. Aqui, a tabela é preenchida do pequeno para o grande, sem recursão.

Os números desta escada, aliás, são os de Fibonacci: 1, 2, 3, 5, 8, 13.

Como só as duas últimas respostas são usadas, daria para guardar duas variáveis no lugar da tabela inteira.

Onde se erra: preencher a tabela na ordem errada. Quando uma casa é calculada, as de que ela depende já precisam estar prontas.

## 91 Testar todas, mas sem repetir

Com moedas de 1, 3 e 4, o guloso erra o troco de 6. Uma tabela não erra: ela guarda o menor número de moedas para cada valor, de 0 até o pedido. Para um valor, teste cada moeda como a última: é 1 mais as moedas do que falta.

A tabela para essas moedas:

[desenho tabela_troco] Para o 6, a última moeda pode ser 1, 3 ou 4. A de 3 dá a melhor conta.

Cada valor testa todas as últimas moedas possíveis. É força bruta, mas barata, porque cada resposta menor já está pronta. O custo é O(valor × moedas), com quaisquer moedas.

Quando não há jeito, a casa guarda infinito, que quer dizer "impossível". Só com moedas de 5, não há como dar 3. E a conta continua funcionando:

    1 + float("inf")          # inf
    min(3, float("inf"))      # 3

Para saber quais moedas usar, e não só quantas, guarde também qual foi a última escolhida em cada valor. Depois, volte pela tabela, como o ratinho voltou do queijo.

Onde se erra: começar o melhor com 0. Nenhuma opção seria menor que ele, e tudo daria 0.

## 92 Por que não ser guloso?

Uma mochila aguenta um certo peso, e cada objeto vai inteiro ou fica. Qual o maior valor possível?

Parece uma boa ideia levar primeiro o que vale mais por quilo. Mas veja com um limite de 5 kg:

[desenho mochila] O guloso leva o A e deixa um buraco. O B sozinho vale mais.

Por quilo, o A vale 3,3, e o B, 3,0. O guloso leva o A, e os 2 kg que sobram ficam vazios.

Testar todas as combinações é O(2ⁿ). A tabela é O(n × limite), muito menos. Ela diz o melhor valor para cada peso, de 0 ao limite. Para cada objeto há duas opções: deixar, e o melhor continua o mesmo, ou levar, e ganhar o valor dele mais o melhor com o peso que sobra.

Com uma linha só de tabela, ela é preenchida do limite para o 0. Assim, a casa consultada ainda é a resposta sem o objeto atual, e ele não entra duas vezes. De frente para trás, o mesmo objeto poderia ser repetido à vontade, o que resolve outro problema.

A mochila aparece em investimentos, cortes de madeira e carga de aviões.

Onde se erra: confundir o peso com o valor. O programa roda e dá uma resposta que parece razoável.

## 93 Tabelas de duas dimensões

Qual é a maior sequência de letras que aparece nos dois textos, na mesma ordem, mesmo com outras no meio? Em "banana" e "bacana" é "baana", com 5 letras.

Quando a resposta depende de duas coisas, a tabela tem linhas e colunas. Cada casa responde a uma pergunta menor: "quanto os i primeiros de a têm em comum com os j primeiros de b?".

[desenho sequencia_comum] Letras iguais: a diagonal mais 1. Diferentes: o maior entre o de cima e o da esquerda.

A resposta fica no canto de baixo. A linha e a coluna de zeros são os textos vazios, e evitam casos especiais.

O git diff usa essa ideia com linhas no lugar de letras: o que está na sequência em comum não mudou, e o resto foi apagado ou acrescentado. Os biólogos fazem o mesmo para comparar DNA.

Onde se erra: a tabela tem uma linha e uma coluna a mais que os textos. Por isso a letra da casa i está na posição i - 1.

## 94 Distância de edição

Quantas mudanças separam "caza" de "casa"? Uma. Cada mudança pode ser trocar, apagar ou pôr uma letra. Se as letras são iguais, vale a diagonal. Se são diferentes, é 1 a mais que a menor das três vizinhas.

[desenho distancia] A resposta fica no canto de baixo: uma mudança.

Também chamada de distância de Levenshtein, por causa do matemático russo que a estudou em 1965. É o que está por trás de "você quis dizer...?".

As três vizinhas correspondem às três mudanças:

| a vizinha | a mudança |
| de cima | apagar uma letra de a |
| da esquerda | pôr uma letra de b |
| da diagonal | trocar uma pela outra |

A primeira linha e a primeira coluna também fazem sentido: para ir de um texto vazio até "abc", são 3 letras a pôr.

O próprio Python usa algo parecido. Escreva `pirnt("oi")`, e ele pergunta se você não quis dizer `print`.

O custo é O(tamanho de a × tamanho de b). Para palavras, é instantâneo. Para dois livros inteiros, já seria demais.

Ela volta no capítulo 12, para entender nomes de lugares digitados com erro.

Onde se erra: considerar que inverter duas letras, como em "csaa", é um erro só. Aqui conta como 2. Há uma variação do algoritmo que trata esse caso.
