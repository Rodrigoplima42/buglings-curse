# Juntando tudo

Um programa de verdade usa várias dessas peças ao mesmo tempo. Este capítulo mostra como dividir um problema em partes e montar uma por vez.

## 100 Juntando as peças

Um programa maior se organiza dividindo responsabilidades. Neste, que controla uma estante de livros, uma classe só guarda os dados de cada livro, e a outra cuida da coleção e das regras.

[desenho estante] Quem usa a `Estante` não mexe na lista: só pede, e ela cuida do resto.

Primeiro, os dados. Uma `dataclass` basta:

    from dataclasses import dataclass

    @dataclass
    class Livro:
        titulo: str
        autor: str
        paginas: int

Depois, a coleção, com as regras dentro dela:

    class Estante:
        def __init__(self):
            self.livros = []

        def guardar(self, livro):
            if livro.paginas <= 0:
                raise ValueError(f"páginas inválidas: {livro.paginas}")
            self.livros.append(livro)

        @property
        def quantos(self):
            return len(self.livros)

        def por_autor(self):
            contagem = {}
            for livro in self.livros:
                contagem[livro.autor] = contagem.get(livro.autor, 0) + 1
            return contagem

        def maiores_que(self, paginas):
            grandes = [l for l in self.livros if l.paginas > paginas]
            return sorted(livro.titulo for livro in grandes)

E então o uso:

    casa = Estante()
    casa.guardar(Livro("Dom Casmurro", "Machado", 256))
    casa.guardar(Livro("Quincas Borba", "Machado", 304))
    casa.guardar(Livro("A Hora da Estrela", "Clarice", 88))

    casa.quantos            # 3
    casa.por_autor()        # {'Machado': 2, 'Clarice': 1}
    casa.maiores_que(200)   # ['Dom Casmurro', 'Quincas Borba']
    casa.guardar(Livro("?", "?", 0))   # ValueError: páginas inválidas: 0

Quase tudo o que aparece ali já passou por esta apostila:

| Peça | Onde rever |
| `@dataclass`, que escreve o `__init__` do `Livro` | seção 81 |
| `raise`, que recusa um livro impossível | seção 89 |
| `@property`, que conta na hora | seção 82 |
| o `get` que começa do zero | seção 73 |
| a compreensão com `if`, que filtra os livros | seção 66 |
| o gerador dentro do `sorted` | seção 98 |

Três ideias ajudam em qualquer programa desse tamanho:

- Confira na entrada. Se nada inválido entra na lista, os outros métodos não precisam se preocupar com isso.
- Calcule em vez de guardar. Um total guardado à parte pode ficar desatualizado, e uma propriedade, não. Uma propriedade pode usar outra.
- Resolva um pedaço por vez. Escreva o primeiro método, teste, e só então vá ao próximo.

Onde se erra: tentar escrever tudo e só então testar. Com cinco partes novas, fica difícil saber qual delas falhou.
