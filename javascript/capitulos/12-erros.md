# Erros

Segurar o que você já esperava, avisar quando algo não dá certo e nunca esconder o resto.

## 87 Um erro que sobe

Quando algo dá errado, o JavaScript abandona a linha, sai da função e vai para quem a chamou, e para quem chamou essa. Sobe até achar um `try`. Se não acha, o programa acaba. Se acha, o `catch` entra em ação, e o programa continua.

    let motivo;
    try {
      null.tamanho;
      motivo = "nunca chega aqui";
    } catch (erro) {
      motivo = erro.name;
    }
    motivo   // "TypeError"

[desenho erro_sobe] A vespa sobe de função em função, até alguém com uma rede.

O resto do `try` é pulado. Depois do `catch`, a vida segue normalmente.

O `catch` recebe o erro, com o nome e a mensagem. Se você não precisa dele, pode tirar os parênteses.

Um erro de escrita não pode ser pego assim, porque o arquivo nem chega a rodar.

Onde se erra: pôr código demais no `try`. Quanto mais linhas, mais erros diferentes caem no mesmo `catch`, e fica difícil saber qual aconteceu. Deixe ali só o que pode falhar por um motivo que você já conhece.

## 88 O que vale a pena lançar

O `throw` interrompe a função e avisa quem chamou que algo deu errado:

    function raiz(n) {
      if (n < 0) throw new RangeError("não há raiz de negativo");
      return Math.sqrt(n);
    }

    raiz(9)    // 3
    raiz(-1)   // RangeError: não há raiz de negativo

[desenho lancar] O `return` entrega um valor. O `throw` solta um aviso que ninguém pode ignorar.

O JavaScript deixa lançar qualquer valor, até um número. Mas quem pega espera um erro de verdade, com alguns campos prontos:

    const e = new Error("acabou o café");
    e.message                 // "acabou o café"
    e.name                    // "Error"
    "acabou o café".message   // undefined

O `stack` é o mais útil: conta em que linha o erro nasceu e quem chamou quem até ali. Um texto não tem nada disso.

Há tipos prontos para casos comuns, como `RangeError`, para um valor fora da faixa, e `TypeError`, para um do tipo errado.

Onde se erra: criar o erro e não lançar. Um `new Error` sozinho em uma linha é só um objeto que ninguém usou, e o programa segue como se estivesse tudo bem.

## 89 Dar nome ao problema

Uma classe que herda de `Error` cria um tipo de erro só seu. Quem pega o erro sabe o que aconteceu sem precisar ler a mensagem. E o erro pode levar dados com ele:

    class ErroDeEstoque extends Error {
      constructor(falta) {
        super(`faltam ${falta}`);
        this.falta = falta;
      }
    }

    const e = new ErroDeEstoque(3);
    e.message                    // "faltam 3"
    e.falta                      // 3
    e instanceof ErroDeEstoque   // true
    e instanceof Error           // true

[desenho erro_com_nome] Ele é das duas classes ao mesmo tempo.

Quem quer pegar qualquer erro continua pegando este. Uma surpresa: o `name` não muda sozinho.

    e.name   // "Error"

Se quiser que ele apareça nas mensagens, escreva `name = "ErroDeEstoque"` no alto da classe.

Onde se erra: decidir pela mensagem, procurando palavras nela. Um dia alguém corrige uma vírgula no texto, e o programa para de reconhecer o erro.

## 90 O silêncio é o pior erro

Um `catch` que aceita tudo esconde até os seus próprios enganos: um nome trocado, um campo que não existe. O programa parece saudável e devolve valores errados. Trate só o que você esperava. O resto, lance de novo.

    import { readFileSync } from "node:fs";

    function lerOuVazio(arquivo) {
      try {
        return readFileSync(arquivo, "utf8");
      } catch (e) {
        if (e.code !== "ENOENT") throw e;
        return "";
      }
    }

    lerOuVazio("nao-existe.txt")   // ""
    lerOuVazio(".")                // Error: EISDIR...

[desenho rede_certa] A rede segura a vespa que você conhece. As outras continuam subindo.

`ENOENT` é o código do sistema para "não existe". Tentar ler uma pasta é outro problema, e continua aparecendo.

O `throw` de dentro do `catch` lança o mesmo erro, com o lugar original guardado.

Onde se erra: um `catch` vazio. É a origem de horas de procura, porque ninguém fica sabendo que algo falhou. Se não há o que fazer com o erro, não o pegue.

## 91 Na saída, sempre

Há muitos jeitos de sair de um `try`: chegar ao fim, dar `return`, lançar um erro. O `finally` roda em todos, logo antes de a função entregar a resposta. É o lugar de fechar o que foi aberto.

    function usar() {
      try {
        console.log("usa");
        return "fim";
      } finally {
        console.log("fecha");
      }
    }

    console.log(usar());

    // usa
    // fecha
    // fim

[desenho na_saida] Três caminhos, e a mesma porta no fim de todos.

O valor do `return` já estava decidido, mas esperou a limpeza.

Um `try` pode ter `catch`, `finally` ou os dois. Com `finally` e sem `catch`, o erro não é tratado: a limpeza roda, e ele continua subindo.

Onde se erra: dar `return` dentro do `finally`. Ele passa por cima do outro e engole até um erro que estivesse subindo:

    const f = () => { try { return 1; } finally { return 2; } };
    f()   // 2
