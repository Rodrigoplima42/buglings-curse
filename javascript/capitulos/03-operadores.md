# Operadores

Contas, comparações e as conversões que o JavaScript faz sem avisar ninguém.

## 14 O sinal com dois trabalhos

O `+` soma números e junta textos. Se os lados são diferentes, quem ganha é o texto. Os outros sinais só sabem fazer contas, então com eles é o texto que vira número:

    "2" + 2     // "22"
    "7" - 2     // 5
    "3" * "4"   // 12

[desenho mais_ou_junta] Basta um texto para o `+` juntar. O menos não sabe fazer isso, e converte.

A conta anda da esquerda para a direita, e o lugar do texto muda o resultado:

    1 + 2 + "a"   // "3a"
    "a" + 1 + 2   // "a12"

No primeiro, `1 + 2` ainda são dois números.

Isso torna o defeito traiçoeiro. O desconto e a multiplicação saem certos, e só a soma dá errado. O `Number` faz de um texto um número. Converta na entrada do programa, assim que o valor chega, e trabalhe só com números dali em diante.

    Number("2") + 2   // 4

Onde se erra: converter o texto vazio. Ele vira 0, e não `NaN`. Um campo que ninguém preencheu parece um zero digitado.

## 15 A comparação que ajuda demais

O `==` nasceu para ser gentil: se os tipos são diferentes, ele converte antes de comparar. As regras da conversão são tantas que quase ninguém sabe de cor, e os resultados não combinam entre si:

    0 == ""      // true
    0 == "0"     // true
    "" == "0"    // false
    null == 0    // false

Se o primeiro e o segundo valem, o terceiro também devia valer.

O `===` não converte nada. Tipos diferentes, resposta `false`, e pronto. O contrário dele é o `!==`.

    5 === "5"   // false
    5 !== "5"   // true

[desenho tres_iguais] O `==` converte e depois compara. O `===` olha o tipo primeiro.

Há um único uso do `==` que muita gente aceita. `x == null` é verdadeiro para `null` e para `undefined`, e para mais nada.

Onde se erra: achar que o `===` resolve tudo. Duas listas com os mesmos itens não são iguais para ele, porque são duas listas. Isso volta na seção 55.

## 16 Dar voltas

O `%` dá o *resto* da divisão. Ele aparece sempre que algo se repete em ciclos: horas, dias da semana, a vez de cada jogador.

    (22 + 5) % 24   // 3
    8 % 2           // 0
    7.5 % 2         // 1.5

[desenho relogio] Às 22 horas, mais 5, são 3 da manhã.

E um número é par quando a sobra por 2 é 0.

A divisão nunca é inteira no JavaScript, porque não há um tipo só para inteiros. Quem corta as casas é você, e há mais de um jeito:

    17 / 5               // 3.4
    Math.trunc(17 / 5)   // 3
    Math.trunc(-3.5)     // -3
    Math.floor(-3.5)     // -4
    Math.round(3.5)      // 4

O `trunc` joga fora o que vem depois do ponto. O `floor` vai sempre para baixo. Nos positivos, os dois dão no mesmo.

Onde se erra: esquecer que, nos negativos, a sobra também é negativa: `-7 % 2` é `-1`. Para saber se um número é ímpar, veja se a sobra é diferente de 0, e não se é igual a 1.

## 17 O sinal vem antes

Para mudar um valor a partir dele mesmo há atalhos. `x += 2` é o mesmo que `x = x + 2`: a conta vem primeiro, e o `=` depois. Funciona com todas, até com o resto, e também com textos:

    let n = 10;
    n *= 3;
    n %= 7;
    n   // 2

    let frase = "bom";
    frase += " dia";
    frase   // "bom dia"

[desenho atalho] Pega o valor, faz a conta e guarda no mesmo nome.

Para somar ou tirar 1, há dois ainda mais curtos: `n++` e `n--`.

Na ordem trocada, o JavaScript entende outra coisa, que também é válida. Um sinal de menos grudado em um número faz dele um número negativo:

    let y = 8;
    y =- 5;
    y   // -5

Nenhum erro aparece, porque não há nada de errado para o JavaScript. O valor antigo se perdeu, e só o resultado denuncia.

Onde se erra: escrever tudo grudado. Com um espaço antes e outro depois, o engano salta aos olhos. Muitos editores arrumam os espaços quando você salva.

## 18 O segundo lado pode nem rodar

O `&&` quer dizer "e", o `||` quer dizer "ou", e o `!` troca verdadeiro por falso.

    true && false   // false
    true || false   // true
    !true           // false

O `&&` desiste no primeiro lado falso, e o `||` para no primeiro verdadeiro. O outro lado nem é calculado, e isso costuma ser usado de propósito:

    const lista = [];
    lista.length > 0 && lista[0].nome === "Ana"   // false

[desenho curto_circuito] A primeira resposta já decide, e a segunda pergunta não é feita.

Sem a primeira parte, ler o nome de algo que não existe derrubaria o programa.

Outra surpresa: eles não devolvem `true` ou `false`, e sim um dos dois lados, aquele em que a decisão foi tomada.

    "sol" && "mar"   // "mar"
    0 && "mar"       // 0

Quando os dois aparecem juntos, o `&&` age antes do `||`. Ponha parênteses, e ninguém precisa lembrar disso.

Onde se erra: ler em voz alta e escrever o que soou bem. "Sócios e crianças entram" pede um `||`, porque basta ser um dos dois. Teste os quatro casos: sim e sim, sim e não, não e sim, não e não.

## 19 Vazio ou só pequeno

Durante muito tempo, o `||` foi o jeito de dar um valor reserva, e você ainda vai vê-lo assim. O problema é que ele joga fora valores bons, só porque contam como falsos:

    0 || 50            // 50
    "" || "sem nome"   // "sem nome"
    false || true      // true

Se alguém pôs o volume em 0, ou deixou o nome vazio, a escolha se perde.

O `??` chegou em 2020 para isso. Ele faz uma pergunta mais precisa: aqui há algum valor? Só `null` e `undefined` contam como falta.

    0 ?? 50                   // 0
    "" ?? "sem nome"          // ""
    undefined ?? "sem nome"   // "sem nome"

[desenho reserva] O zero é um valor. Só a falta de valor chama a reserva.

Misturar os dois na mesma conta é proibido sem parênteses, para ninguém ter que adivinhar a ordem:

    1 || 2 ?? 3   // SyntaxError

Onde se erra: não testar com 0, com `""` e com `false`. São justamente os valores em que os dois discordam, e os últimos em que se pensa.

## 20 Um décimo não cabe

O computador guarda números em base 2, com um espaço fixo. Nessa base, um décimo é uma dízima, como 1/3 é na nossa: 0,333... O que fica guardado é o valor mais próximo que cabe.

    0.1 + 0.2    // 0.30000000000000004
    0.5 + 0.25   // 0.75

[desenho decimo] Um quarto cai em cima de uma marca. Um décimo cai entre duas.

Metades, quartos e oitavos cabem certinho. Não é um defeito do JavaScript: quase todas as linguagens guardam os decimais assim.

Para mostrar, o `toFixed` arredonda. Mas cuidado, porque ele devolve um texto:

    (0.1 + 0.2).toFixed(2)   // "0.30"

Os inteiros são exatos até uns 9 quatrilhões. É por isso que, com dinheiro, o melhor é contar em centavos e só dividir no fim:

    (10 + 20) / 100   // 0.3

Onde se erra: comparar dois decimais com `===`. Quando a conta não pode ser feita em inteiros, veja se a diferença é bem pequena: `Math.abs(a - b) < 0.0001`.

## 21 Uma conta sem resposta

O JavaScript não para quando uma conta não faz sentido. Ele devolve `NaN`, de "not a number", e segue. O nome engana, porque ele é do tipo `number`:

    Number("oi")   // NaN
    typeof NaN     // "number"
    NaN + 1        // NaN
    NaN === NaN    // false

Ele não é igual a si mesmo porque dois resultados sem sentido não são, por isso, o mesmo resultado. A regra vem de um padrão que vale para quase todas as linguagens. Para reconhecê-lo, há uma pergunta própria:

    Number.isNaN(Number("oi"))   // true

[desenho nan_espalha] Uma conta sem sentido estraga todas as que vêm depois.

Existe também uma `isNaN` sozinha, mais antiga. Ela converte antes de perguntar, e responde sim para qualquer texto que não seja número:

    isNaN("oi")          // true
    Number.isNaN("oi")   // false

Onde se erra: proteger o programa só com comparações. Com `NaN`, todas dão falso. Tanto `NaN < 0` quanto `NaN >= 0` são `false`, e a sua conferência deixa passar.
