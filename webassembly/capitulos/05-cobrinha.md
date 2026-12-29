# Projeto: a cobrinha

As ideias por trás do jogo: um tabuleiro em uma fila só, um passo de cada vez e a sorte que vem de fora.

## 16 Duas dimensões em uma fila

Um tabuleiro tem linhas e colunas, mas a memória é uma fila só. A solução é pôr uma linha depois da outra. Toda tela, foto ou planilha é guardada assim, e a conta é sempre a mesma: a linha vezes a largura, mais a coluna.

[desenho fila_e_tabuleiro] O tabuleiro na tela e na memória. A linha 1 começa onde a linha 0 acaba.

    const LARGURA = 8;
    const casa = (coluna, linha) => linha * LARGURA + coluna;
    casa(0, 1)   // 8
    casa(4, 7)   // 60

No xadrez, contando do canto de cima, a casa 60 é a do rei branco no começo do jogo. O caminho de volta usa as duas partes da divisão: o resto é a coluna, e o resultado é a linha.

    (func (export "onde") (param $casa i32) (result i32 i32)
      local.get $casa   ;; pilha: 60
      i32.const 8       ;; pilha: 60 8
      i32.rem_u         ;; pilha: 4
      local.get $casa   ;; pilha: 4 60
      i32.const 8       ;; pilha: 4 60 8
      i32.div_u         ;; pilha: 4 7
    )

[separa]

    modulo.onde(60)   // [4, 7]

Andar também vira uma conta curta. Para o lado, soma-se ou tira-se 1. Para baixo ou para cima, a largura inteira.

[desenho vizinhos] Os vizinhos de uma casa, em um tabuleiro de 8 colunas.

A altura não aparece em nenhuma dessas contas. Ela só diz quando parar.

Na cobrinha, cada casa é um byte, e por isso a posição já é o endereço. Se cada casa fosse um `i32`, faltaria multiplicar por 4 no fim, como na seção 12.

O tamanho do tabuleiro não está escrito no módulo. Ele vem do JavaScript, como uma global importada, e o mesmo `.wasm` serve para um jogo pequeno ou grande:

    (import "js" "largura" (global $largura i32))
    (func (export "abaixo") (param $casa i32) (result i32)
      local.get $casa
      global.get $largura
      i32.add
    )

[separa]

    const importa = { js: { largura: 20 } };
    modulo.abaixo(3)   // 23

Onde se erra: multiplicar pela altura. Em um tabuleiro quadrado dá certo por acaso, e o erro só aparece no dia em que ele deixa de ser quadrado.

## 17 O estado e o passo

Quase todo jogo é feito de duas coisas. O *estado* é tudo o que precisa ser lembrado. O *passo* muda o estado um pouquinho.

[desenho estado_e_passo] O jogo que você vê é o passo repetido muitas vezes por segundo, com um desenho depois de cada um.

Aqui está uma bolinha que vai e volta em um corredor de 5 casas. O estado são dois números, onde ela está e para que lado vai:

    (global $x (export "x") (mut i32) (i32.const 3))
    (global $dx (mut i32) (i32.const 1))

    (func (export "passo")
      ;; a próxima casa fica fora do corredor? então inverta
      global.get $x
      global.get $dx
      i32.add
      i32.const 5
      i32.ge_u
      if
        i32.const 0
        global.get $dx
        i32.sub
        global.set $dx
      end

      ;; x = x + dx
      global.get $x
      global.get $dx
      i32.add
      global.set $x
    )

[separa]

    const caminho = [];
    for (let vez = 0; vez < 8; vez++) {
      modulo.passo();
      caminho.push(modulo.x.value);
    }
    caminho   // [4, 3, 2, 1, 0, 1, 2, 3]

O `i32.ge_u` pega as duas pontas do corredor com uma pergunta só, e a seção 20 conta como.

Guardar a direção como um número evita um caso para cada lado. Somar -1 já é voltar. Em um tabuleiro, são dois números, e a mesma soma serve para as quatro direções:

| Direção | `dx` | `dy` |
| direita | 1 | 0 |
| esquerda | -1 | 0 |
| baixo | 0 | 1 |
| cima | 0 | -1 |

O teclado não move nada. Ele só muda a direção, e o próximo passo usa a nova. Assim a cobra anda no mesmo ritmo, por mais depressa que alguém aperte as teclas.

Uma direção ela precisa recusar: a contrária à atual. A cobra bateria no próprio pescoço.

Onde se erra: usar `local.get $x` para ler o estado. Se a função tiver um parâmetro com o mesmo nome, nem há erro. Ela lê o parâmetro, e não a global.

## 18 O corpo que envelhece

O jeito mais direto de guardar uma cobra é uma lista com todas as partes, em que se põe na frente e se tira de trás. Funciona, mas dá trabalho sem listas prontas.

Aqui, o próprio tabuleiro guarda tudo. O número de cada casa diz por quantos passos ela ainda vai ser cobra. A cabeça tem o maior, e o rabo vale 1.

[desenho corpo_em_numeros] Tirar 1 de tudo e escrever a cabeça na frente. A cobra andou, e ninguém precisou saber onde estava o rabo.

Em JavaScript, com uma fileira só, um passo é assim:

    let fila = [0, 1, 2, 3, 4, 0];
    fila = fila.map((n) => Math.max(n - 1, 0));
    fila[5] = 4;
    fila   // [0, 0, 1, 2, 3, 4]

Para a cobra crescer, basta pular a parte do meio uma vez. Ninguém envelhece, a cabeça avança, e o rabo fica onde está:

    fila = [0, 0, 1, 2, 3, 0];
    fila[5] = 4;
    fila   // [0, 0, 1, 2, 3, 4]

O custo é passar pelo tabuleiro inteiro a cada passo. Parece muito, mas são umas 200 casas, e o WebAssembly faz isso em bem menos de um milésimo de segundo. Muitas vezes, o jeito mais simples já é rápido o bastante.

Onde se erra: tirar 1 sem olhar antes. Um byte não tem negativos, e zero menos um dá a volta. O tabuleiro inteiro se enche de cobra:

    const casa = new Uint8Array(1);
    casa[0] -= 1;
    casa[0]   // 255

## 19 A sorte vem de fora

Um computador só faz contas, e a mesma conta dá sempre o mesmo resultado. A sorte precisa vir de algum lugar, e um módulo não tem de onde tirar. Por isso ele pede.

Este é o botão aleatório de um tocador de música, que nunca repete a que acabou de tocar:

    (import "js" "sortear" (func $sortear (param i32) (result i32)))
    (global $ultima (mut i32) (i32.const -1))

    (func (export "musica") (result i32)
      (local $escolha i32)
      loop $de_novo
        i32.const 5
        call $sortear
        local.tee $escolha
        global.get $ultima
        i32.eq
        br_if $de_novo
      end
      local.get $escolha
      global.set $ultima
      local.get $escolha
    )

Repare que esse laço não tem condição para parar, só para voltar. Enquanto o sorteio der a mesma, tenta de novo. A cobrinha faz igual para achar uma casa vazia para a comida.

[desenho sorte_de_fora] O módulo pede um número e não sabe de onde ele veio.

No navegador, quem responde é o `Math.random`. Em um teste, pode ser uma lista combinada, e o jogo fica igual todas as vezes:

    const combinados = [2, 2, 2, 4, 4, 0];
    const importa = { js: { sortear: () => combinados.shift() } };
    modulo.musica()   // 2
    modulo.musica()   // 4
    modulo.musica()   // 0

Para sortear de verdade, a função é `(n) => Math.floor(Math.random() * n)`, que dá de 0 até `n - 1`.

Essa troca é uma boa ideia em qualquer programa. O que muda a cada vez, como a sorte e a hora, vem de fora. O resto fica fácil de testar.

Onde se erra: sortear a comida antes de a cabeça entrar na casa nova. A casa ainda parece vazia, e a comida pode cair justo nela.

## 20 O truque do número sem sinal

Um corredor tem duas pontas, então seriam duas perguntas: passou do zero ou passou da largura? Basta uma, por causa de como os números negativos são guardados.

Com 32 bits, dá para escrever uns 4 bilhões de números diferentes. Eles formam uma roda: depois do último vem o zero. Um a menos que o zero é o último de todos. Com sinal, chamamos esse último de -1. Sem sinal, ele é 4294967295. Os bits são os mesmos.

[desenho roda_dos_numeros] O mesmo ponto da roda tem dois nomes. O `_s` lê o de dentro, e o `_u`, o de fora.

    -1 >>> 0           // 4294967295
    4294967295 | 0     // -1

No JavaScript, o `>>> 0` lê os bits sem sinal, e o `| 0`, com sinal. No WebAssembly, quem decide é cada instrução. Para o `i32.lt_u`, -1 é maior do que qualquer largura:

    (func (export "dentro") (param $x i32) (param $largura i32)
      (result i32)
      local.get $x
      local.get $largura
      i32.lt_u
    )

[separa]

    modulo.dentro(3, 10)    // 1
    modulo.dentro(10, 10)   // 0
    modulo.dentro(-1, 10)   // 0

Quem sai pela esquerda cai na mesma conta de quem sai pela direita. Esse truque aparece em muito código que precisa ser rápido.

Com as regras prontas, o que sobra para o JavaScript é pouco. Ele chama o passo várias vezes por segundo, avisa quando uma seta é apertada e pinta a memória do módulo:

    function pintar(pincel, largura, altura) {
      const total = largura * altura;
      const casas = new Uint8Array(modulo.memoria.buffer, 0, total);
      casas.forEach((valor, i) => {
        const coluna = i % largura;
        const linha = Math.floor(i / largura);
        pincel.fillStyle = valor > 0 ? "purple" : "white";
        pincel.fillRect(coluna * 20, linha * 20, 20, 20);
      });
    }

[desenho quem_faz_o_que] As regras do jogo ficam no módulo. O navegador só empresta o relógio, o teclado e a tela.

Onde se erra: conferir a parede depois de calcular a casa. Fora do tabuleiro, a conta ainda dá um endereço, só que de outra linha. Com largura 10, a coluna -1 da linha 2 é a casa 19, a última da linha de cima.
