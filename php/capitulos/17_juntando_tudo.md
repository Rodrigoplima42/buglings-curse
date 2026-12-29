# Juntando tudo

Pedaços pequenos, que se protegem sozinhos.

## 100 Um programa inteiro

É assim que o PHP é escrito hoje: tipos, classes curtas, erros com nome e funções sobre arrays. Cada classe cuida de uma coisa.

O `Livro` não deixa existir um livro errado:

    declare(strict_types=1);

    final readonly class Livro
    {
        public function __construct(
            public string $titulo,
            public int $centavos,
        ) {
            if ($centavos <= 0) {
                throw new InvalidArgumentException("preço $centavos?");
            }
        }
    }

    new Livro("Mapas", 0)   // InvalidArgumentException: preço 0?

A `Cesta` não precisa conferir nada, porque confia nisso:

    final class Cesta
    {
        /** @var Livro[] */
        private array $livros = [];

        public function por(Livro ...$novos): static
        {
            $this->livros = [...$this->livros, ...$novos];
            return $this;
        }

        public function total(): int
        {
            $precos = array_map(fn($l) => $l->centavos, $this->livros);
            return array_sum($precos);
        }

        public function titulos(): string
        {
            return implode(", ", array_column($this->livros, "titulo"));
        }
    }

O programa só junta as peças, e a aparência fica para o fim:

    $cesta = new Cesta();
    $cesta->por(new Livro("Ventos", 3990), new Livro("Marés", 2500));

    $cesta->titulos()   // "Ventos, Marés"
    $cesta->total()     // 6490
    number_format($cesta->total() / 100, 2, ",", ".")   // "64,90"

[desenho camadas] Cada peça confere o que é seu, e a de cima confia na de baixo.

Quando houver vários defeitos, siga sempre o primeiro que aparecer. Conserte, rode e leia de novo. Os outros podem mudar no caminho.

Alguns bons próximos passos:

- o servidor que já vem no PHP, para fazer páginas de verdade, com `php -S localhost:8000`
- o PDO, para conversar com um banco de dados usando consultas preparadas
- o Composer, que baixa e organiza as bibliotecas de um projeto
- o PHPUnit, para escrever testes
- o Laravel ou o Symfony, quando quiser montar um site grande

[desenho despedida] O amendoim é seu. Bom trabalho.

Onde se erra: tentar decorar os nomes das funções. Ninguém os sabe todos. Deixe o manual, em php.net, sempre aberto em uma aba.
