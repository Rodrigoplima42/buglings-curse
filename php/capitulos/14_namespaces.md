# Namespaces

Um projeto grande usa código de muita gente, e os nomes se repetem.

## 91 Nome e sobrenome

Muita gente cria uma classe chamada `Cliente`. O *namespace* dá um sobrenome a cada uma, separado por barras invertidas. Ele vai no começo do arquivo:

    namespace Escola;

    class Aluno {}

    Aluno::class   // "Escola\\Aluno"

[desenho sobrenome] Duas classes com o mesmo nome, em famílias diferentes.

O nome completo começa com uma barra, como em `\Escola\Aluno`. O `use` é um apelido, para não ter de escrevê-lo sempre:

    namespace Loja;
    use DateTimeImmutable;
    use InvalidArgumentException as DadoRuim;

    new DateTimeImmutable("2026-01-02")->format("d/m")   // "02/01"
    DadoRuim::class   // "InvalidArgumentException"

Se uma função não existe no namespace, o PHP usa a dele. Com as classes não é assim, e daí vem a surpresa:

    namespace Banco;
    new DateTimeImmutable()   // Error: Class "Banco\DateTimeImmutable"

O `use` não carrega arquivo nenhum. Em projetos, quem acha o arquivo certo pelo nome da classe é o Composer.

Onde se erra: esquecer o `use` de um erro que vai no `catch`. O PHP procura um que não existe, não reclama, e nada é segurado.
