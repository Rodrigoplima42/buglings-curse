# Primeiros passos

Mostrar algo na tela, escrever textos e entender o que o JavaScript diz quando não entende você.

## 1 Onde o JavaScript roda

O JavaScript nasceu em 1995, dentro de um navegador, para dar vida às páginas. A primeira versão ficou pronta em dez dias. Hoje ele também roda fora do navegador, com o *Node*, que é o que se usa aqui.

O `console.log` mostra algo na tela. Ele é uma *função*, e o que vai entre os parênteses é o que ela recebe:

    console.log("sol");
    console.log("mar");

    // sol
    // mar

[desenho dois_lugares] A mesma linguagem, em dois lugares.

O Node lê o arquivo inteiro antes de rodar a primeira linha. Se há um problema de escrita em qualquer lugar, nada roda, nem o que vem antes dele. Todo parêntese que abre, por exemplo, precisa fechar:

    console.log("sol";   // SyntaxError

O ponto e vírgula no fim da linha é quase sempre opcional, porque o JavaScript completa os que faltam. Aqui ele aparece sempre, para não depender disso.

Onde se erra: procurar o defeito só no ponto marcado pela mensagem. Ali é onde o JavaScript desistiu de entender. O que falta costuma estar um pouco antes.

## 2 Código ou texto

As aspas dizem onde um *texto* começa e onde acaba. O que está fora delas é lido como código: nomes, contas, comandos.

    console.log("3 + 4");   // 3 + 4
    console.log(3 + 4);     // 7

[desenho aspas] Entre aspas, o JavaScript só copia. Fora delas, ele calcula.

Tanto faz usar aspas duplas ou simples, desde que o começo e o fim sejam iguais. Se o próprio texto tem aspas, use as do outro tipo em volta, ou ponha uma barra invertida antes de cada uma:

    console.log('Ela disse "oi"');     // Ela disse "oi"
    console.log("Ela disse \"oi\"");   // Ela disse "oi"

A barra também cria caracteres especiais. `\n` é uma quebra de linha: duas teclas no arquivo, e um caractere só no texto.

    "a\nb".length   // 3

Onde se erra: copiar código de um site ou de um editor que troca as aspas retas por curvas. Elas são parecidas, mas o JavaScript não as entende.

## 3 Um nome precisa ser exato

Para o JavaScript, `cidade` e `Cidade` são tão diferentes quanto gato e rato.

    const cidade = "Olinda";
    cidade   // "Olinda"
    Cidade   // ReferenceError: Cidade is not defined

[desenho letra_trocada] Uma letra diferente já faz outro nome, e esse ninguém criou.

Há um costume que ajuda a acertar. Nomes comuns começam com minúscula. Com maiúscula começam as classes, do capítulo 11, como `Date` e `Map`.

Este erro é diferente do anterior. Um problema de escrita impede o programa de começar. Um nome desconhecido só aparece quando a linha roda, e o que vem antes dela já aconteceu.

`ReferenceError` quer dizer "não conheço esse nome". Pode ser uma letra trocada, uma variável que nunca foi criada ou uma que não existe naquele ponto.

Onde se erra: ler `is not defined` e criar o que falta. Se o nome é de algo que já vem pronto, compare letra por letra. O editor ajuda: ele completa os nomes que conhece.

## 4 Anotações para pessoas

O JavaScript pula os *comentários*. Eles não aparecem na tela nem mudam o resultado. Depois de `//`, tudo até o fim da linha é comentário. Entre `/*` e `*/`, ele pode ocupar várias linhas ou ficar no meio de uma:

    const total = 10 /* reais */ + 5;
    total   // 15

[desenho comentario] A mesma linha, para quem lê e para o JavaScript.

Dentro de um texto, as barras são só letras:

    console.log("https://exemplo.com");   // https://exemplo.com

Um bom comentário conta o porquê. O que a linha faz, ela mesma já diz.

Ele também serve para desligar uma linha por um tempo, sem apagá-la. Muitos editores fazem isso com `Ctrl + /`.

Nesta apostila, o comentário verde no fim da linha é o resultado dela.

Onde se erra: pôr um `/* */` dentro de outro. O primeiro `*/` fecha tudo, e o resto volta a ser código. Para desligar um pedaço grande, prefira as duas barras em cada linha.

## 5 Vírgulas separam

Em uma chamada, cada vírgula separa um valor do próximo. A função recebe todos, na ordem, e decide o que fazer com eles. O `console.log` mostra um ao lado do outro, com um espaço no meio.

    console.log("total:", 3 * 4, "reais");   // total: 12 reais

[desenho virgulas] Primeiro as contas, depois a chamada. O `console.log` só vê o 12.

Ele aceita qualquer coisa, e mostra listas e objetos de um jeito fácil de ler:

    console.log("notas", [7, 9]);   // notas [ 7, 9 ]

Por isso é a ferramenta mais usada para descobrir o que há de errado em um programa: basta mostrar uma variável no meio do caminho.

Sem nada entre os parênteses, ele só pula uma linha.

Onde se erra: pôr a vírgula do lado de dentro das aspas. Ali ela é parte do texto e não separa nada. Entre dois valores, ela precisa ficar do lado de fora.
