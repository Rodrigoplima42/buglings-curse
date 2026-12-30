# Guardar no navegador

O que continua lá depois de fechar a página, e o cuidado para ler de volta.

## 84 Um baú de textos

O `localStorage` guarda textos com um nome, no navegador da pessoa. Eles continuam lá depois de fechar a página:

    localStorage.setItem("apelido", "Bia");
    localStorage.getItem("apelido")   // "Bia"
    localStorage.getItem("outro")     // null

    localStorage.removeItem("apelido");
    localStorage.getItem("apelido")   // null

[desenho bau_de_textos] A página fecha, e o baú fica.

O `??` dá um valor para quando vier `null`:

    localStorage.getItem("apelido") ?? "visitante"   // "visitante"

Cada site tem o seu, e um não vê o do outro. Cabem uns 5 MB. O `sessionStorage` é igual, mas some ao fechar a aba. O `localStorage.clear()` apaga tudo.

Onde se erra: guardar ali uma senha ou algo importante. Qualquer script da página lê, e a pessoa pode limpar o navegador a qualquer hora. E esquecer que tudo vira texto:

    localStorage.setItem("pontos", 7);
    localStorage.getItem("pontos") + 1   // "71"

## 85 Guardar listas e objetos

Para guardar algo que não é um texto, transforme em JSON, um jeito de escrever dados como texto:

    const pessoa = { nome: "Lia", anos: 9 };
    JSON.stringify(pessoa)   // '{"nome":"Lia","anos":9}'

    localStorage.setItem("pessoa", JSON.stringify(pessoa));
    const volta = JSON.parse(localStorage.getItem("pessoa"));
    volta.anos               // 9
    volta === pessoa         // false

[desenho embrulhar] O `stringify` embrulha, e o `parse` desembrulha.

O que volta é uma cópia. Mudar o objeto não muda o que está guardado: é preciso guardar de novo.

O JSON aceita textos, números, `true` e `false`, `null`, arrays e objetos. Uma função e um `undefined` somem. Uma data vira texto, e volta como texto.

Na primeira visita não há nada, e o `getItem` devolve `null`. Por isso a reserva, entre aspas, porque o `parse` quer um texto:

    JSON.parse(localStorage.getItem("lista") ?? "[]")   // []

Onde se erra: guardar o array direto. Ele vira um texto com vírgulas, e parece funcionar com um item só:

    localStorage.setItem("paes", ["broa", "sonho"]);
    localStorage.getItem("paes")   // "broa,sonho"

## 86 Textos que parecem outra coisa

O que sai do `localStorage` é texto, e um texto só é falso quando está vazio:

    Boolean("false")   // true
    Boolean("0")       // true
    Boolean("")        // false
    Boolean(null)      // false

[desenho texto_falso] Para o `if`, a palavra "false" é um texto como outro qualquer.

Para um sim ou não, compare com o texto guardado:

    localStorage.setItem("som", "ligado");
    localStorage.getItem("som") === "ligado"      // true
    localStorage.getItem("noite") === "ligado"    // false

Se nada foi guardado, `null` não é igual a "ligado", e o resultado é `false`. Se o normal é estar ligado, pergunte pelo contrário: `!== "desligado"`.

Outra saída é guardar só quando está ligado, e apagar quando não está, com o `removeItem`.

Uma função que recebe o estado e arruma a página toda serve para o começo e para o clique. Assim os dois nunca ficam diferentes.

Onde se erra: testar só o caminho de ligar. Quase todo defeito de preferência está em desligar e voltar.

## 87 Não confie no que ficou guardado

O que está no navegador da pessoa pode ter sido escrito por uma versão antiga da sua página, por outro script, ou por ela mesma. Leia como quem recebe de um estranho:

    function lerConfig() {
      const padrao = { som: true, nivel: 1 };
      try {
        const guardado = JSON.parse(localStorage.getItem("config"));
        return { ...padrao, ...guardado };
      } catch {
        return padrao;
      }
    }

    lerConfig()                                // { som: true, nivel: 1 }
    localStorage.setItem("config", '{"nivel":4}');
    lerConfig()                                // { som: true, nivel: 4 }
    localStorage.setItem("config", '{"niv');
    lerConfig()                                // { som: true, nivel: 1 }

O `try` tenta. Se algo dentro dele dá erro, o `catch` assume, e o resto do script continua.

[desenho espalhar] O `...` espalha as propriedades de um objeto em outro. Quem vem depois ganha.

Assim, o que falta no guardado vem do padrão. Quando o formato muda, isso cobre propriedades novas. Para mudanças maiores, troque o nome guardado, como `"config2"`.

Onde se erra: pôr o script inteiro em um `try`. O erro some, e você nunca fica sabendo o que quebrou. Cerque só a linha que pode falhar, e só se souber o que fazer no lugar.
