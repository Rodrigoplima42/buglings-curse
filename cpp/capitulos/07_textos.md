# Textos

Montar mensagens, recortar pedaços, procurar e ler o que a pessoa digitou. O tipo dos textos é o `std::string`, e ele convive com um parente mais antigo.

## 44 Juntando textos

O `+` junta dois `std::string`, ou um `std::string` e um texto entre aspas.

    std::string a = "boa";
    a + " noite"        // "boa noite"
    a + '!'             // "boa!"
    a + " " + "tarde"   // "boa tarde"
    "boa" + " tarde"    // não compila

O texto entre aspas não é um `std::string`. É um bloco de letras na memória, herdado do C, sem método nenhum, e dois deles não sabem somar. O `std::string` é um tipo da biblioteca, que cresce, soma e sabe o próprio tamanho.

[desenho dois_textos] O texto do C só acaba no zero escondido. O `std::string` carrega o tamanho e as ferramentas.

Basta um dos lados ser `std::string` para o `+` funcionar, e o resultado também é um. A conta vai da esquerda para a direita, e por isso quem importa é o começo da fila.

Para transformar um texto entre aspas, escreva `std::string("boa")`. Para um número, use `std::to_string`.

Onde se erra: somar um número a um texto entre aspas. Compila, e anda dentro do bloco:

    std::string surpresa = "abcdef" + 2;
    surpresa   // "cdef"

## 45 Um caractere do texto

`texto[i]` é o caractere na posição `i`, e `texto.size()` é o tamanho. A contagem começa em 0, então a última posição é o tamanho menos um.

    std::string cor = "verde";
    cor[2]       // 'r'
    cor[4]       // 'e'
    cor.size()   // 5
    cor.at(9)    // std::out_of_range

[desenho posicoes] A posição diz a distância até o começo. A primeira letra está a zero passos dele.

Os colchetes não conferem se a posição existe. O `at` confere, e lança uma exceção.

O `size` conta bytes, e não letras. Em UTF-8, o formato mais comum hoje, uma letra com acento ocupa dois:

    std::string fruta = "maçã";
    fruta.size()   // 6

Onde se erra: usar o próprio tamanho como posição. Em um `std::string`, ali existe um zero escondido, que marca o fim. Nada quebra: você só recebe um caractere invisível e não entende por quê.

## 46 Mudando um texto

Em Java, C# e Python, um texto pronto nunca muda. Em C++, o texto é seu, e você mexe direto nele.

    std::string s = "casa";
    s[3] = 'o';
    s += "s";
    s   // "casos"
    s.insert(0, "des");
    s   // "descasos"

[desenho trocar_letra] A letra é trocada no lugar. Nenhum texto novo foi criado.

Por dentro, ele guarda as letras em um bloco de memória com alguma folga. Enquanto couber, acrescentar é só escrever no espaço livre. Quando enche, ele pega um bloco maior e leva tudo para lá, sem você notar.

Ao copiar com `=`, os dois textos ficam independentes. Mudar um não afeta o outro.

Onde se erra: tentar trocar uma letra por um texto. Cada posição guarda exatamente um `char`, com aspas simples. Para trocar um pedaço por outro de tamanho diferente, existe o `s.replace(posição, quantidade, texto)`.

    s[0] = "D";   // não compila

## 47 Um pedaço do texto

`texto.substr(posição, quantidade)` copia um pedaço do texto. O segundo número é quantos caracteres pegar, e não onde terminar. Sem ele, vai até o fim.

    std::string hora = "08:45:30";
    hora.substr(3, 2)    // "45"
    hora.substr(3)       // "45:30"
    hora.substr(3, 99)   // "45:30"
    hora.substr(20)      // std::out_of_range

[desenho fatias] `hora.substr(3, 2)`: começa na posição 3 e leva 2.

Com uma quantidade grande demais, ele pega o que houver. Já a posição do começo precisa existir.

O resultado é um texto novo, e o original fica como estava.

Onde se erra: usar números fixos em um texto que varia. Se a hora vier como "8:45", todas as posições mudam. Nesse caso, primeiro é preciso achar o separador, que é o assunto da próxima seção.

## 48 Procurando no texto

`texto.find(algo)` devolve a posição em que achou. Quando não acha, devolve um número especial e enorme, o `std::string::npos`.

    std::string s = "banana";
    s.find("na")                         // 2
    s.find("na", 3)                      // 4
    s.find("ba")                         // 0
    s.find("uva") == std::string::npos   // true

O segundo argumento diz de onde começar a procurar. É assim que se acham as vezes seguintes.

A posição 0 é válida: quer dizer "achei logo no começo". Então como dizer "não achei"? A saída foi reservar o maior número possível, que nenhum texto alcança.

[desenho achou_ou_nao] Achar no começo dá 0. Não achar dá um número gigante.

Para as pontas, há perguntas prontas, que já respondem com um `bool`:

    s.starts_with("ba")   // true
    s.ends_with("nu")     // false

Onde se erra: usar o resultado direto como sim ou não. Dá errado nas duas pontas: não achar é um número enorme, que vira `true`, e achar no começo é 0, que vira `false`. Compare sempre com o `npos`.

## 49 De texto para número

O texto `"42"` são dois caracteres, um 4 e um 2. O número 42 é outra coisa na memória, e o C++ não converte um no outro sozinho. Quem faz isso é o `std::stoi`, de *string to int*. O caminho de volta é o `std::to_string`.

    std::stoi("15") + 1        // 16
    std::to_string(15) + "1"   // "151"
    std::stod("2.5") * 2       // 5
    std::stoi("abc")           // std::invalid_argument

[desenho texto_numero] Os mesmos sinais na tela, dois valores sem relação nenhuma.

O `stoi` lê até onde dá e ignora o resto, o que às vezes ajuda e às vezes esconde um erro:

    std::stoi("10 reais")   // 10
    std::stoi("3.99")       // 3

Onde se erra: tratar um algarismo solto como número. Um `char` vale o código dele na tabela de letras. Como os algarismos são vizinhos nela, basta descontar o `'0'`:

    '7' + 0     // 55
    '7' - '0'   // 7

## 50 Lendo o que foi digitado

O `std::cin` lê do teclado. As setas mostram para onde o valor vai: no `cout`, apontam para a tela; no `cin`, para a variável.

    // digitado: Rio 40 graus
    std::string cidade;
    int valor = 0;
    std::cin >> cidade >> valor;
    cidade   // "Rio"
    valor    // 40

[desenho fila_do_teclado] Cada `>>` tira da fila um valor, do tipo da variável. O que sobra espera a próxima leitura.

O que a pessoa digita fica em uma fila. Cada `>>` pula os espaços e as quebras de linha, lê um valor e para no próximo espaço.

Onde se erra: pedir um `int` e receber letras. A leitura falha, e tudo o que vier depois também falha. Ponha a leitura dentro de um `if`: ela mesma responde se deu certo. Aqui, a próxima palavra da fila é `graus`:

    if (std::cin >> valor) {
        std::cout << "li " << valor;
    } else {
        std::cout << "isso não é um número";
    }

    // isso não é um número

## 51 Lendo a linha inteira

O `>>` para no primeiro espaço. Em um nome completo ou uma frase, o espaço faz parte do valor. O `std::getline` lê tudo até a quebra de linha.

    // digitado: café com leite
    // digitado: pão
    std::string pedido;
    std::getline(std::cin, pedido);
    pedido   // "café com leite"

Um terceiro argumento troca a quebra de linha por outro separador, e aí ele serve para dividir um texto em pedaços. O `std::istringstream`, de `<sstream>`, deixa ler de um texto pronto como se fosse digitado:

    std::istringstream itens("sal,óleo,arroz");
    std::string item;
    while (std::getline(itens, item, ',')) {
        std::cout << "[" << item << "]";
    }

    // [sal][óleo][arroz]

Onde se erra: um `>>` seguido de um `getline`. O `>>` deixa a quebra de linha na fila, e o `getline` a encontra logo de cara:

[desenho sobrou_na_fila] A linha acaba onde começa. Para pular o que sobrou, leia antes com `std::cin >> std::ws`.
