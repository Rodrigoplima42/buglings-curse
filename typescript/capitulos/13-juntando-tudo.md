# Juntando tudo

Um programa pequeno, do texto que chega até a resposta, com o tipo indo na frente.

## 100 O tipo primeiro

Comece pelo tipo da resposta. Com ele pronto, o TypeScript passa a cobrar o resto: que valor falta, que caso foi esquecido. Este programa cuida de uma biblioteca, e recebe os pedidos como textos.

    type Livro = { titulo: string; livres: number };
    type Resposta =
      | { ok: true; livro: Livro }
      | { ok: false; motivo: string };

    type Acao = "pegar" | "devolver";

O pedido chega como texto, e um texto pode ser qualquer coisa. Uma comparação o transforma em uma das opções:

    function lerAcao(texto: string): Acao | null {
      return texto === "pegar" || texto === "devolver" ? texto : null;
    }

    lerAcao("pegar")    // "pegar"
    lerAcao("rasgar")   // null

[desenho caminho_do_pedido] O texto entra solto. A cada passo, a forma fica mais certa.

Nenhum `as` foi preciso. O tipo saiu da própria pergunta. Com a ação já conferida, uma tabela diz o que cada uma faz com os exemplares:

    const soma: Record<Acao, number> = { pegar: -1, devolver: 1 };

E a função junta as partes:

    function atender(livro: Readonly<Livro>, pedido: string): Resposta {
      const acao = lerAcao(pedido);
      if (acao === null) {
        return { ok: false, motivo: `não conheço "${pedido}"` };
      }
      const livres = livro.livres + soma[acao];
      if (livres < 0) return { ok: false, motivo: "não há exemplares" };
      return { ok: true, livro: { ...livro, livres } };
    }

Para mostrar, uma pergunta na etiqueta basta:

    function contar(r: Resposta): string {
      return r.ok ? `${r.livro.titulo}: ${r.livro.livres}` : r.motivo;
    }

    const til: Livro = { titulo: "Til", livres: 1 };
    contar(atender(til, "pegar"))      // "Til: 0"
    contar(atender(til, "devolver"))   // "Til: 2"
    contar(atender(til, "rasgar"))     // 'não conheço "rasgar"'
    contar(atender({ ...til, livres: 0 }, "pegar"))
    // "não há exemplares"

Leia de novo procurando o que cada tipo evita. A união marcada impede uma resposta com livro e motivo ao mesmo tempo. O `Record` cobra uma linha para cada ação nova. O `Readonly` garante que o livro de quem chamou volta como foi.

[desenho amanhecer] A noite acabou, os tipos foram embora, e o programa roda.

Onde se erra: brigar com o tipo no fim, depois de tudo escrito. Quando ele reclama, costuma ter achado um caso de verdade.

Depois daqui, há o Handbook, o guia oficial, de graça no site do TypeScript, e os type-challenges, no GitHub, para quem gostou dos tipos. Melhor ainda: ponha tipos em algo seu.
