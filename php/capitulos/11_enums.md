# Enums

Quando só existem algumas respostas possíveis, dá para escrever todas.

## 83 Uma lista fechada

Com um texto, qualquer coisa passa: `"grande"`, `"Grande"`, `"gramde"`. O erro só aparece bem depois. Um *enum* é um tipo com todos os valores escritos, e nada além deles.

    enum Naipe
    {
        case Ouros;
        case Copas;
        case Paus;

        public function vermelho(): bool
        {
            return $this !== self::Paus;
        }
    }

    Naipe::Copas->vermelho()   // true
    Naipe::Copas->name         // "Copas"
    Naipe::Espada              // Error: Undefined constant

[desenho lista_fechada] São só estas cartas. Uma que não está na lista para o programa na hora.

Cada caso é um objeto único. Por isso dá para comparar com `===`, usar no `match` e pedir no tipo de um parâmetro:

    function simbolo(Naipe $n): string
    {
        return match ($n) {
            Naipe::Ouros => "O",
            Naipe::Copas => "C",
            Naipe::Paus => "P",
        };
    }

    simbolo(Naipe::Paus)   // "P"
    simbolo("Paus")        // TypeError

O `cases` devolve todos, na ordem em que foram escritos. Serve para montar uma lista de opções:

    array_column(Naipe::cases(), "name")   // ["Ouros", "Copas", "Paus"]

Onde se erra: tentar mostrar um caso com o `echo`. Ele não é um texto. Use o `name`.

## 84 Um valor para cada caso

Bancos, formulários e arquivos só conhecem textos e números. Um enum com valores faz a tradução nos dois sentidos.

    enum Cor: string
    {
        case Azul = "#00f";
        case Verde = "#0f0";
    }

    Cor::Azul->value       // "#00f"
    Cor::from("#0f0")      // Cor::Verde
    Cor::from("#fff")      // ValueError
    Cor::tryFrom("#fff")   // null

[desenho traducao] Para sair, `value`. Para entrar, `from` ou `tryFrom`.

A escolha entre os dois diz o que você pensa daquele valor. Se ele veio do seu próprio banco, um desconhecido é um defeito, e o erro é bem-vindo. Se veio de uma pessoa, é normal, e o `null` permite tratar com calma:

    Cor::tryFrom("rosa") ?? Cor::Azul   // Cor::Azul

O tipo pode ser `string` ou `int`. Todos os casos precisam de um valor, sem repetir.

Onde se erra: confundir `name` com `value`. O `name` é a palavra do código, e pode mudar quando alguém arrumar os nomes. O que vai para o banco é o `value`.
