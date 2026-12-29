# Juntando tudo

O último exercício do curso junta records, listas, laços, exceções e streams em um programa só. Aqui está o jeito de pensar que ajuda a chegar até o fim.

## 100 Juntando as peças

Um programa maior se organiza dividindo responsabilidades. Um `record` descreve um item e as contas que dizem respeito só a ele. Uma classe cuida da coleção e das regras.

Três ideias ajudam:

- *Cada conta mora com seus dados.* Se o item sabe calcular o próprio valor, quem o usa só precisa perguntar.
- *Confira na entrada.* Se nada inválido entra na lista, os outros métodos não precisam se preocupar com isso. E, com a lista `private`, não há outra entrada.
- *Resolva um pedaço por vez.* Faça o primeiro método funcionar antes de olhar o seguinte.

[desenho estante] Tudo passa pelos métodos. A lista de livros é assunto só da estante.

Veja uma estante de livros, com as três ideias:

    record Livro(String titulo, int paginas) {
        boolean grande() {
            return paginas > 200;
        }
    }

    class Estante {
        private final List<Livro> livros = new ArrayList<>();

        void guardar(Livro livro) {
            if (livro.paginas() <= 0) {
                throw new IllegalArgumentException("livro sem páginas");
            }
            livros.add(livro);
        }

        int quantos() {
            return livros.size();
        }

        Optional<Livro> buscar(String titulo) {
            return livros.stream()
                    .filter(l -> l.titulo().equalsIgnoreCase(titulo))
                    .findFirst();
        }

        List<String> grandes() {
            return livros.stream()
                    .filter(Livro::grande)
                    .map(Livro::titulo)
                    .sorted()
                    .toList();
        }
    }

Quem usa a estante não sabe que existe uma lista lá dentro:

    var estante = new Estante();
    estante.guardar(new Livro("Vidas Secas", 176));
    estante.guardar(new Livro("Dom Casmurro", 256));
    estante.guardar(new Livro("Capitães da Areia", 280));
    estante.quantos()   // 3
    estante.grandes()   // [Capitães da Areia, Dom Casmurro]
    estante.buscar("vidas secas").isPresent()   // true
    estante.buscar("Iracema").isPresent()       // false
    estante.guardar(new Livro("X", 0));   // IllegalArgumentException
    estante.livros()                            // não compila

Repare onde cada coisa ficou. Saber se um livro é grande é assunto do livro. Recusar um livro sem páginas é assunto da estante, no único lugar por onde se entra. E a busca devolve um `Optional`, porque pode não achar nada.

Se um dia a lista virar um mapa, para a busca ficar mais rápida, só a classe `Estante` muda.

Onde se erra: escrever tudo e só então testar. Com várias partes novas, fica difícil saber qual delas falhou.
