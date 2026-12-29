# O desconhecido

O que fazer quando ninguém sabe o tipo, e os jeitos de calar a conferência, que custam caro.

## 43 Um buraco na rede

O `any` aceita qualquer coisa e deixa fazer qualquer coisa. Com ele, o TypeScript sai do caminho. Até o que não faz sentido é aceito, e quem descobre é o usuário:

    const x: any = "oi";
    x.nada.existe           // TypeError
    const y = x.tamanho;    // tipo: any

[desenho any_dorme] Com `any`, a coruja dorme. Tudo passa, e o rato também.

Ele se espalha. O que sai de um `any` também é `any`, e passa a valer para quem o recebe. Uma única anotação pode desligar meio programa. E ele entra até onde não devia:

    const n: number = x;
    typeof n   // "string"

O `any` existe para migrar código antigo aos poucos. Em código novo, quase sempre há algo melhor: o tipo certo, uma união, ou o `unknown`, que vem a seguir. Algumas funções do JavaScript devolvem `any`, como o `JSON.parse`. Dê um tipo ao resultado assim que ele chegar.

Onde se erra: achar que um código sem erros está conferido. Com `any` no meio, o silêncio não quer dizer nada.

## 44 Uma caixa fechada

`any` e `unknown` aceitam qualquer valor. A diferença está na saída. O `any` deixa você enfiar a mão sem olhar. O `unknown` exige abrir a caixa antes.

    const dado: unknown = JSON.parse("[1, 2]");
    dado.length;   // não compila
    // 'dado' is of type 'unknown'.

[desenho caixa_fechada] Cada pergunta abre um pouco mais a caixa, até dar para usar o que há dentro.

Cada pergunta estreita um pouco mais:

    function descrever(v: unknown): string {
      if (v === null) return "nada";
      if (typeof v === "object") return "objeto";
      return typeof v;
    }

    descrever(null)   // "nada"
    descrever([])     // "objeto"
    descrever(5)      // "number"

O `null` vem primeiro por um motivo antigo: no JavaScript, `typeof null` também dá `"object"`.

Use-o no que vem de fora do programa: um arquivo, a resposta de um site, o que alguém digitou.

Onde se erra: passar do `unknown` direto para o tipo que você espera, com `as`. Isso não abre a caixa. Só cola nela uma etiqueta.

## 45 Uma pergunta que ensina

O TypeScript só acompanha perguntas simples, feitas ali mesmo. Se a pergunta está dentro de uma função que devolve `boolean`, ele vê um sim ou não, e pode não saber do que se tratava. Escrever `v is Date` no lugar de `boolean` conta.

    function ehData(v: unknown): v is Date {
      return v instanceof Date;
    }

    const coisas: unknown[] = [1, new Date(0), "a"];
    const datas = coisas.filter(ehData);   // tipo: Date[]
    datas.length                           // 1

[desenho guarda] A resposta sai com um selo, e quem perguntou passa a saber o tipo.

O `filter` entende essa forma, e a lista que sai já tem o tipo certo. Com o programa rodando, a função continua devolvendo só `true` ou `false`. A frase no tipo é uma informação a mais, para quem confere.

Desde 2024, na versão 5.5, ele descobre sozinho alguns casos curtos. Quando a pergunta tem mais de um passo, a frase ainda é sua.

Onde se erra: mentir. O TypeScript acredita no que você escreveu, sem conferir se o corpo pergunta a coisa certa. Se a função disser sim para o que não é, o erro volta a aparecer só com o programa rodando.

## 46 Uma etiqueta não muda o conteúdo

O `as` só diz ao TypeScript "confie em mim, o tipo é este". Quando o programa roda, ele já foi apagado, e nada acontece ali. É como escrever "açúcar" em um pote de sal.

    const cru: unknown = "7";
    const n = cru as number;   // tipo: number
    typeof n                   // "string"
    n.toFixed(2)               // TypeError

[desenho etiqueta_falsa] O nome na etiqueta mudou. A peça dentro do pote é a mesma.

Quem converte de verdade são funções, que rodam e criam outro valor:

    Number("7") + 1   // 8
    String(7) + "1"   // "71"

O `as` tem os seus usos, sempre que você sabe algo que o TypeScript não tem como saber. Cada um deles é um ponto em que a conferência foi desligada. Convém ter poucos. Se os tipos não têm nada a ver, ele nem aceita:

    "7" as number;   // não compila

Onde se erra: fazer o que essa mensagem ensina, "convert the expression to 'unknown' first". Passar por `unknown` engana o TypeScript de vez. A mensagem está dizendo que os tipos não têm nada em comum. Leve isso a sério.

## 47 A chave pode não estar lá

O `get` de um `Map` devolve o valor ou `undefined`, porque a chave pode não existir. Perguntar antes com `has` parece bastar, mas o TypeScript não liga uma chamada à outra. Para ele, o `get` pode devolver `undefined` em qualquer momento.

    const idades = new Map([["Ana", 30]]);
    if (idades.has("Ana")) {
      idades.get("Ana").toFixed();   // não compila
    }

O jeito é pegar uma vez, guardar e perguntar pelo valor guardado:

    const ana = idades.get("Ana");   // tipo: number | undefined
    if (ana !== undefined) {
      console.log(ana + 1);          // 31
    }

[desenho pegar_uma_vez] Duas idas ao armário são duas perguntas. Traga a peça e olhe para ela.

O `!` no fim diz "eu garanto que há algo". Se não houver, cai do mesmo jeito:

    idades.get("Zé")!.toFixed()   // TypeError

Onde se erra: ler "possibly undefined" como implicância. O seu teste usou uma chave que existe. O TypeScript está pensando nas outras.
