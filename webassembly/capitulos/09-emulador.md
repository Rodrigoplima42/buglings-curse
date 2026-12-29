# Projeto: um emulador

A teoria por trás de uma máquina que nunca existiu: buscar, entender e fazer, até rodar um jogo inteiro.

## 39 Uma máquina de mentira

O CHIP-8 foi inventado em 1977 para facilitar a vida de quem fazia jogos. Ele nunca existiu em um chip. Era um programa que fingia ser um computador. O WebAssembly é a mesma ideia, uns 40 anos depois.

Um *emulador* é isso: um programa que se comporta como outra máquina. Ele guarda em variáveis tudo o que ela teria em circuitos.

[desenho maquina_por_dentro] Tudo o que há dentro do CHIP-8. Em Rust, cada parte vira um campo de uma struct.

| Parte | O que é |
| memória | 4096 bytes, para o programa e os dados dele |
| `V0` a `VF` | 16 *registradores*, que são variáveis de um byte |
| `I` | um registrador que guarda um endereço |
| `pc` | o endereço da próxima instrução |
| pilha | para onde voltar de cada chamada |
| tela | 64 por 32 pontos, acesos ou apagados |
| teclas | 16, numeradas de 0 a F |
| relógio e som | dois contadores que diminuem sozinhos |

E então repete, sem parar, três etapas: buscar a próxima instrução, entender o que ela pede e fazer. É só isso que um processador faz, inclusive o do seu computador.

[desenho ciclo] Buscar, entender, fazer. Um jogo inteiro é essa volta, repetida centenas de vezes por segundo.

O CHIP-8 é todo descrito em *hexadecimal*, uma contagem em que cada algarismo vai de 0 a F. O A vale 10, o B vale 11, e o F, 15. Em Rust, um número assim começa com `0x`:

    0x0A    // 10
    0x10    // 16
    0xFF    // 255
    0x200   // 512
    format!("{:X}", 254)   // "FE"

A vantagem é que dois algarismos são exatamente um byte, de `00` a `FF`. Os programas começam no endereço `0x200`. Os 512 bytes de antes eram usados pelo próprio CHIP-8, e os jogos contam com isso.

Onde se erra: devolver ao JavaScript o endereço da máquina, e não o do campo `memoria`. Os dois são parecidos, mas entre eles pode haver outros campos.

## 40 Buscar

Cada instrução do CHIP-8 tem 4 algarismos em hexadecimal, ou seja, 2 bytes. Este é um programa inteiro, com o endereço de cada uma:

    200: 6005   // V0 = 5
    202: 6107   // V1 = 7
    204: 8014   // V0 = V0 + V1
    // no fim: V0 = 12, V1 = 7

Na memória, são seis bytes em sequência: `60 05 61 07 80 14`. Para refazer uma instrução, é preciso juntar dois deles, e um número de dois bytes pode ser guardado em duas ordens:

    u16::from_be_bytes([0x12, 0x34]) == 0x1234   // true
    u16::from_le_bytes([0x12, 0x34]) == 0x3412   // true

[desenho qual_vem_primeiro] Os mesmos dois bytes, lidos nas duas ordens.

Com o pedaço maior primeiro, chama-se *big endian*, que é a ordem em que a gente escreve. O CHIP-8 usa essa. Com o menor primeiro, é *little endian*, a do WebAssembly e do seu processador, como na seção 11. Por isso não dá para ler os dois bytes de uma vez: é preciso dizer a ordem.

O `pc` anda 2 logo na busca, antes de a instrução ser feita. Quando ela mandar pular para outro lugar, vai bastar trocar o `pc`. E quando mandar guardar para onde voltar, ele já aponta para a seguinte.

Onde se erra: somar 1 ao `pc`. A próxima instrução começaria no meio desta, e o programa viraria uma sequência sem sentido.

## 41 Entender

Os quatro algarismos de uma instrução estão grudados em um número só. Na `7A05`, o 7 diz o que fazer: somar. O A diz em qual registrador, o `VA`. O `05` é o número.

Ao descrever as instruções, usa-se um modelo: `7XNN`, em que X é um registrador e NN, um número de dois algarismos. Duas operações separam as partes:

    let instrucao: u16 = 0x7A05;
    instrucao >> 12              // 7
    instrucao >> 8 & 0xF == 10   // true
    instrucao & 0xFF             // 5

[desenho cortar_em_pedacos] O `>>` empurra algarismos para fora, e o `&` só deixa passar onde o outro lado tem F.

O `>> 8` empurra 8 bits para a direita, que são dois algarismos. O `& 0xF` apaga tudo, menos o último. Em Rust, o `>>` é feito antes do `&`, e não precisa de parênteses.

Com as partes separadas, um `match` decide o que fazer. Este não executa nada, só explica. Um programa assim se chama *desmontador*:

    fn explicar(instrucao: u16) -> String {
        let x = instrucao >> 8 & 0xF;
        let nn = instrucao & 0xFF;
        match instrucao >> 12 {
            0x1 => format!("vai para {:03X}", instrucao & 0xFFF),
            0x6 => format!("V{x:X} = {nn}"),
            0x7 => format!("V{x:X} = V{x:X} + {nn}"),
            _ => String::from("não conheço"),
        }
    }

    explicar(0x7A05)   // "VA = VA + 5"
    explicar(0x1204)   // "vai para 204"
    explicar(0xE0A1)   // "não conheço"

Nos circuitos de um processador de verdade há uma parte só para isso, chamada decodificador.

No emulador, uma instrução desconhecida causa um pânico com o número dela na mensagem. Assim, quando faltar uma, você descobre qual é.

Onde se erra: esquecer o `& 0xF` depois de empurrar. Sobraria `0x7A` no lugar de `0xA`, e não existe registrador com esse número.

## 42 Contas com bits

Algumas instruções não veem os registradores como números, e sim como filas de 8 bits. A conta é feita coluna por coluna:

[desenho tres_contas_de_bits] O "ou" acende se um dos dois estiver aceso. O "e", se os dois estiverem. O "ou exclusivo", se só um estiver.

    0b1100 | 0b1010   // 14
    0b1100 & 0b1010   // 8
    0b1100 ^ 0b1010   // 6

O `^` tem uma propriedade curiosa. Feito duas vezes com o mesmo número, volta ao começo:

    let segredo: u8 = 77 ^ 42;
    segredo        // 103
    segredo ^ 42   // 77

O CHIP-8 usa isso para desenhar e apagar, como mostra a seção 46.

Um registrador tem um byte e vai até 255. Passando disso, dá a volta, como um relógio que passa da meia-noite. Os jogos usam isso de propósito. Para andar para trás, somam 255, que é o mesmo que tirar 1:

    250_u8.wrapping_add(10)   // 4
    10_u8.wrapping_add(255)   // 9

O `+` comum não serve aqui. Sem otimização, ele causa um pânico quando o número não cabe. O `wrapping_add` diz que dar a volta é o que você quer.

Onde se erra: usar `|` no lugar de `||`, ou o contrário. Um trabalha com os bits de dois números. O outro, com duas respostas de sim ou não.

## 43 O vai-um

Ao somar no papel, quando uma coluna passa de 9, vai um para a próxima. O CHIP-8 faz igual quando a soma passa de 255. O último registrador, o `VF`, fica com 1 se passou e com 0 se coube.

    200_u8.overflowing_add(100)   // (44, true)
    20_u8.overflowing_add(100)    // (120, false)

O `overflowing_add` devolve o resultado, já com a volta, e se ela aconteceu.

[desenho vai_um] 200 + 100 é 300. No byte cabem 44, e o um que sobrou, que vale 256, vai para o `VF`.

Com esse aviso, dá para somar números maiores do que um byte, usando dois registradores para cada um. Este programa soma 300 e 500:

    200: 602C   // V0 = 44, a parte de baixo do 300
    202: 6101   // V1 = 1, a de cima: 256 + 44 = 300
    204: 62F4   // V2 = 244, a parte de baixo do 500
    206: 6301   // V3 = 1, a de cima: 256 + 244 = 500
    208: 8024   // V0 = V0 + V2, e VF avisa que passou
    20A: 81F4   // V1 = V1 + VF
    20C: 8134   // V1 = V1 + V3
    // no fim: V0 = 32, V1 = 3

São 3 vezes 256 mais 32, que dá 800.

Os jogos usam mais a subtração, e para comparar. Depois de `VX - VY`, o `VF` fica com 1 se deu para tirar, ou seja, se `VX` era maior ou igual.

O seu processador tem a mesma coisa. O WebAssembly não. Foi uma escolha: avisos escondidos dificultam a tradução para processadores diferentes. Quem precisa compara os números.

Onde se erra: trocar o sinal da subtração. No CHIP-8, 1 quer dizer que deu certo, e 0, que faltou.

## 44 Pular a próxima

Não há `if` nem laço no CHIP-8. Há um salto, e quatro instruções que pulam a próxima se algo for verdade:

| Instrução | O que faz |
| `1NNN` | vai para o endereço NNN |
| `3XNN` | pula a próxima se `VX` for igual a NN |
| `4XNN` | pula a próxima se `VX` for diferente de NN |
| `5XY0` | pula a próxima se `VX` for igual a `VY` |
| `9XY0` | pula a próxima se `VX` for diferente de `VY` |

Com elas se faz tudo. A máquina não sabe multiplicar, então este programa calcula 5 vezes 3 somando:

    200: 6000   // V0 = 0, o total
    202: 6100   // V1 = 0, as voltas
    204: 7003   // V0 = V0 + 3
    206: 7101   // V1 = V1 + 1
    208: 3105   // V1 é 5? então pula a próxima
    20A: 1204   // volta para 204
    20C: 6201   // V2 = 1, só para mostrar que acabou
    // no fim: V0 = 15, V1 = 5, V2 = 1

[desenho pular_a_proxima] Enquanto `V1` não chega a 5, o salto acontece. Quando chega, ele é pulado, e o programa segue.

É assim que todo processador faz os `if` e os laços: comparar e saltar. O salto pode ir para qualquer endereço, até para o meio de um desenho. Aí a máquina tenta fazer do desenho uma instrução.

Compare com a seção 9. O WebAssembly também salta, mas só para um bloco que esteja em volta. Perde-se liberdade, e ganha-se a certeza de que o programa nunca sai do trilho.

Pular a próxima é só somar 2 ao `pc`, que já apontava para ela desde a busca.

Onde se erra: no `1NNN`, somar NNN ao `pc`. O endereço é contado do começo da memória, e não de onde o programa está.

## 45 Chamar e voltar

Uma função é um pedaço de programa que pode ser chamado de vários lugares e que, no fim, volta para onde estava. Para voltar, é preciso ter anotado o lugar. O `2NNN` anota o `pc` e vai para NNN. O `00EE` volta para o último endereço anotado.

    200: 6003   // V0 = 3
    202: 220A   // chama a função que está em 20A
    204: 220A   // chama de novo
    206: 1206   // salta para si mesma: o programa para aqui
    20A: 8004   // V0 = V0 + V0
    20C: 00EE   // volta
    // no fim: V0 = 12

Uma função pode chamar outra, que chama outra. A última a começar é a primeira a terminar, e por isso os endereços ficam em uma pilha:

[desenho pilha_de_voltas] Cada chamada põe um endereço no topo. Cada volta tira o de cima.

Em Rust, um `Vec` já é uma pilha. O `push` põe no topo, e o `pop` tira. Como ela pode estar vazia, o `pop` devolve um `Option`:

    let mut pilha: Vec<u16> = Vec::new();
    pilha.push(0x204);
    pilha.pop()   // Some(516)
    pilha.pop()   // None

É daí que vem o nome do erro *stack overflow*, a pilha que transborda. Uma função que chama a si mesma sem parar enche a pilha de endereços.

Em um processador comum, essa pilha fica na mesma memória dos dados, e um programa com defeito pode escrever por cima de um endereço de volta. Muitas invasões começam assim. No WebAssembly ela fica escondida, e o programa não a alcança.

Onde se erra: trocar o `pc` antes de guardá-lo. A função voltaria para o próprio começo e nunca terminaria.

## 46 Desenhar

Uma figura no CHIP-8 tem 8 pontos de largura e até 15 de altura. Cada linha é um byte, e cada bit é um ponto. Com um pouco de esforço, dá para vê-la nos números:

    for linha in [0x5A_u8, 0xBD, 0x3C, 0xFF, 0xA5] {
        println!("{linha:08b}");
    }

    // 01011010
    // 10111101
    // 00111100
    // 11111111
    // 10100101

[desenho figura_em_bits] Os mesmos cinco bytes, com os bits 1 acesos.

Para saber se um ponto está aceso, empurra-se o byte até ele ser o último bit. O da esquerda é o que mais anda:

    let linha: u8 = 0b0101_1010;
    let coluna = 1;
    linha >> (7 - coluna) & 1   // 1

Desenhar, aqui, é inverter, e não acender. Por isso, desenhar a mesma figura duas vezes no mesmo lugar a apaga: é o `^` da seção 42 voltando ao começo. Para mover algo, o jogo desenha em cima do antigo e depois no lugar novo.

[desenho inverter] A bola encosta no tijolo. O ponto que os dois têm em comum se apaga, e o `VF` avisa.

É daí que vem o piscar dos jogos daquela época. Por um instante, a figura não está em lugar nenhum.

O `VF` responde de graça a pergunta mais importante de um jogo: a bola bateu em alguma coisa? Se algum ponto que era para acender já estava aceso, sim.

Onde se erra: pôr zero no `VF` dentro do laço, quando não há batida. Um ponto sem batida apagaria o aviso de outro. O zero vem uma vez só, antes de tudo.

## 47 Mostrar um número

Para a máquina, 207 é um byte só. Para mostrá-lo, é preciso descobrir três algarismos que não estão guardados em lugar nenhum. A divisão e o resto fazem isso:

    let pontos: u8 = 207;
    pontos / 100       // 2
    pontos / 10 % 10   // 0
    pontos % 10        // 7

[desenho separar_algarismos] A divisão corta o fim do número. O resto fica só com o fim.

Você nunca pensa nisso porque alguém já escreveu. O `console.log` e o `println!` fazem essa mesma conta a cada número que mostram.

O CHIP-8 não sabe dividir, e por isso tem uma instrução só para separar, a `FX33`. Ela guarda os três algarismos na memória, a partir do endereço que está em `I`:

    200: 63CF   // V3 = 207
    202: A300   // I = 300
    204: F333   // guarda 2, 0 e 7 a partir de 300
    206: F265   // lê de 300 em diante para V0, V1 e V2
    // no fim: V0 = 2, V1 = 0, V2 = 7

O outro lado do problema é o desenho de cada algarismo. Ele fica no começo da memória, com 5 bytes para o 0, depois 5 para o 1, até o F. O desenho do 7 começa no endereço 35, que é 7 vezes 5.

[desenho fonte] Cada algarismo é uma figura de 4 por 5 pontos, guardada em 5 bytes.

Onde se erra: fazer a conta do endereço em `u8`. O resultado cabe, mas o `I` é um `u16`, e o Rust não mistura os dois. Converta antes de multiplicar.

## 48 Perguntar ou ser avisado

O navegador avisa: quando uma tecla é apertada, ele chama uma função sua. O CHIP-8 pergunta: a cada volta do laço, o jogo olha se a tecla está apertada agora.

[desenho perguntar_ou_avisar] A lista de teclas fica no meio. O aviso do navegador escreve nela, e a pergunta do jogo lê.

    const apertadas = new Set();
    const aviso = (tecla, desceu) =>
      desceu ? apertadas.add(tecla) : apertadas.delete(tecla);

    aviso("a", true);
    apertadas.has("a")   // true
    aviso("a", false);
    apertadas.has("a")   // false

Na página, quem chama a função são os avisos `keydown` e `keyup`. Quase todo jogo funciona assim, até os de hoje. É por isso que dá para andar segurando a tecla, sem depender da velocidade com que o teclado repete.

Uma instrução do CHIP-8, a `FX0A`, para a máquina até alguém apertar algo. Só que um módulo WebAssembly não pode ficar parado esperando, porque a página inteira travaria. O truque é voltar o `pc` 2 bytes. A máquina faz a mesma instrução de novo no próximo passo, e no outro, até haver uma tecla.

As 16 teclas formavam um quadrado, e os emuladores costumam pô-las no lado esquerdo do teclado:

[desenho teclados] As teclas do CHIP-8 e o lugar delas em um teclado comum.

Onde se erra: ler o X como se fosse a tecla. Na `EX9E`, ele diz em qual registrador está o número dela.

## 49 O tempo e a sorte

Um jogo precisa andar na mesma velocidade em qualquer computador. O CHIP-8 tem um contador que diminui sozinho, 60 vezes por segundo, até zero. O jogo põe um número nele e fica perguntando se já acabou:

    200: 6003   // V0 = 3
    202: F015   // relógio = V0
    204: F107   // V1 = relógio
    206: 3100   // chegou a zero? então pula a próxima
    208: 1204   // volta e pergunta de novo
    20A: 6201   // V2 = 1: o tempo passou
    // no fim: V0 = 3, V1 = 0, V2 = 1

[desenho relogio_e_passos] Uma máquina mais rápida pergunta mais vezes, mas o relógio diminui no mesmo ritmo.

Um segundo dividido em 60 não foi escolhido à toa. As TVs da época trocavam de imagem 60 vezes por segundo, e muitas telas de hoje também.

O contador para no zero, em vez de dar a volta. Em Rust, é o `saturating_sub`:

    3_u8.saturating_sub(1)   // 2
    0_u8.saturating_sub(1)   // 0

A sorte também precisa de um truque. A máquina faz uma conta que embaralha o número anterior. O resultado parece sorteado, mas o mesmo começo, a *semente*, dá sempre a mesma sequência:

    fn proximo(n: u32) -> u32 {
        n.wrapping_mul(1664525).wrapping_add(1013904223)
    }

    proximo(1)                       // 1015568748
    proximo(proximo(1))              // 1586005467
    proximo(proximo(proximo(1)))     // 2165703038
    proximo(1) == proximo(1)         // true

O JavaScript escolhe a semente, que pode ser a hora. No fim, um `&` corta o sorteio: com `& 7`, só saem números de 0 a 7.

Onde se erra: diminuir o contador com `-= 1` sem olhar. Parado em zero, ele daria a volta para 255, e o som nunca mais pararia.

## 50 Ligar tudo

A máquina está completa. Falta o ritmo. O navegador chama uma função 60 vezes por segundo, antes de cada desenho, e em cada uma a máquina dá alguns passos e um tique do relógio.

    const PASSOS = 12;
    let passos = 0;
    let tiques = 0;
    function quadro() {
      for (let vez = 0; vez < PASSOS; vez++) passos++;
      tiques++;
      requestAnimationFrame(quadro);
    }

    for (let vez = 0; vez < 60; vez++) quadro();
    passos   // 720
    tiques   // 60

São 720 instruções por segundo. Parece pouco, e é: o seu processador faz bilhões. Mas foi o bastante para muitos jogos.

[desenho camadas] Quatro máquinas, uma dentro da outra. Só a de fora é de metal.

Pense em quantas camadas há nesse jogo:

- o jogo foi escrito para o CHIP-8, um processador que nunca existiu;
- o CHIP-8 é um programa seu, em Rust;
- o Rust virou WebAssembly, outro processador que não existe;
- o navegador traduz isso para o processador de verdade.

E ainda sobra tempo de folga em cada quadro.

Há muitos programas de CHIP-8 na internet, em arquivos `.ch8`, feitos por gente que escreve jogos para ele até hoje. Alguns contam com pequenas diferenças entre as versões da máquina e podem se comportar de um jeito estranho.

Daqui, os próximos passos são o `wasm-bindgen`, para projetos com Rust e JavaScript, e o WASI, para WebAssembly fora do navegador. E, se bateu a curiosidade, o Game Boy é o emulador que muita gente faz depois deste.

Onde se erra: dar o tique dentro do laço dos passos. O relógio correria 12 vezes mais rápido, e o jogo também.
