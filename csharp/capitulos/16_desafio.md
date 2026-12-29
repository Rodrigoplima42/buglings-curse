# Juntando tudo

Um programa de verdade usa várias dessas peças ao mesmo tempo. Este capítulo mostra como dividir um problema em partes e montar uma por vez.

## 100 Juntando as peças

Um programa maior se organiza dividindo responsabilidades. Neste, que controla uma estante de livros, um `record` só guarda os dados de cada livro, e a classe cuida da coleção e das regras.

[desenho estante] Quem usa a `Estante` não mexe na lista: só pede, e ela cuida do resto.

Os dados cabem em uma linha:

    record Livro(string Titulo, string Autor, int Paginas);

Antes de escrever a classe, imagine como ela será usada. No arquivo, o uso também vem primeiro:

    var casa = new Estante();
    casa.Guardar(new Livro("Quincas Borba", "Machado", 304));
    casa.Guardar(new Livro("Dom Casmurro", "Machado", 256));
    casa.Guardar(new Livro("A Hora da Estrela", "Clarice", 88));

    casa.Quantos                     // 3
    casa.MaioresQue(200)             // ["Dom Casmurro", "Quincas Borba"]
    casa.Buscar("Iracema")?.Autor    // null
    casa.Guardar(new Livro("?", "?", 0));   // ArgumentException

Por último, a coleção, com as regras dentro dela:

    class Estante
    {
        private readonly List<Livro> livros = [];

        public int Quantos => livros.Count;

        public void Guardar(Livro livro)
        {
            if (livro.Paginas <= 0)
            {
                throw new ArgumentException($"páginas: {livro.Paginas}");
            }
            livros.Add(livro);
        }

        public Livro? Buscar(string titulo)
        {
            return livros.FirstOrDefault(l => l.Titulo == titulo);
        }

        public List<string> MaioresQue(int paginas)
        {
            return livros
                .Where(l => l.Paginas > paginas)
                .OrderBy(l => l.Titulo)
                .Select(l => l.Titulo)
                .ToList();
        }
    }

Quase tudo o que aparece ali já passou por esta apostila:

| Peça | Onde rever |
| o `record`, que é só dados | seção 80 |
| a lista `private`, que só a classe mexe | seções 62 e 84 |
| a propriedade calculada com `=>` | seção 66 |
| o `throw`, que recusa um livro impossível | seção 91 |
| o `Livro?` e o `?.`, para quando não há | seções 70 e 97 |
| `Where`, `OrderBy` e `Select`, em sequência | seções 94 e 96 |

Três ideias ajudam em qualquer programa desse tamanho:

- Calcule em vez de guardar. Um total guardado à parte pode ficar desatualizado, e uma propriedade calculada, não. Uma pode usar a outra.
- Confira na entrada. Se nada inválido entra na lista, os outros métodos não precisam se preocupar com isso. E, com a lista `private`, não há outra entrada.
- Monte a consulta em passos. Diga em voz alta o que quer: "só estes, nesta ordem, só o nome". Cada pedaço é um método do LINQ.

Onde se erra: escrever tudo e só então testar. Com cinco partes novas, fica difícil saber qual delas falhou.
