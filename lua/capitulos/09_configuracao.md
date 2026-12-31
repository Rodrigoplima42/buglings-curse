# Projeto: um leitor de configuração

Do texto de um arquivo até uma tabela pronta para usar, e de volta para o arquivo.

## 65 Conjuntos nos padrões

O projeto deste capítulo lê arquivos de configuração como este, linha por linha:

    volume = 7
    nome = Sala

[desenho etapas_config] Cada seção deste capítulo faz uma parte do caminho.

Para separar as linhas, é preciso mais uma peça dos padrões. Entre colchetes fica um conjunto: qualquer um dos caracteres serve. Com `^` no começo, é o contrário, qualquer um menos esses:

    print(("sim ou não"):match("[aeiou]"))     --> i
    print(("nome: Ana"):match("[^:]*"))        --> nome

Assim, `[^\n]*` é "tudo até a quebra de linha".

O padrão só pega linhas que terminam com `\n`. Se o arquivo não terminar com uma, a última se perde, e por isso é comum acrescentar uma antes:

    local texto = "a\nb"
    local n = 0
    for _ in (texto .. "\n"):gmatch("([^\n]*)\n") do n = n + 1 end
    print(n)                                   --> 2

Para um arquivo de verdade, `io.lines(nome)` já entrega linha por linha.

Onde se erra: arquivos feitos no Windows, em que cada linha termina com `\r\n`. O `\r` fica pendurado no fim, invisível.

## 66 Guloso ou modesto

O `*` e o `+` pegam o máximo que der. O `-` pega o mínimo, e só cresce se for preciso para o resto do padrão casar:

    print(("[a] e [b]"):match("%[.*%]"))     --> [a] e [b]
    print(("[a] e [b]"):match("%[.-%]"))     --> [a]

[desenho guloso] O guloso vai até o último colchete. O modesto para no primeiro.

O `^` no começo do padrão prende no início do texto, e o `$` no fim prende no final. Com os dois, o padrão precisa explicar o texto inteiro.

    print(("abc123"):match("^%d+$"))         --> nil
    print(("123"):match("^%d+$"))            --> 123

Tirar os espaços das pontas é tão comum que outras linguagens têm uma função pronta, a trim. No Lua, cada um escreve a sua.

Onde se erra: usar o `-` no fim do padrão sem o `$`. Como ele quer o mínimo, não pega nada.

## 67 Olhar só o começo

As linhas vazias e as que começam com `#` devem ser ignoradas.

Há dois jeitos de saber como um texto começa. Um é cortar:

    local s = "http://lua.org"
    print(s:sub(1, 4) == "http")      --> true

Ou com um padrão preso no início pelo `^`:

    print(s:find("^http") ~= nil)     --> true

[desenho comentarios] Só as linhas com algo a dizer passam.

Com o `sub` não há surpresas com os caracteres especiais, e por isso ele é a escolha mais segura quando o começo procurado vem de uma variável.

O `and` só avalia o segundo lado se o primeiro for verdadeiro. Isso serve de proteção, como em `t and t.nome`, que não cai se t for `nil`:

    local t
    print(t and t.nome)               --> nil

Onde se erra: procurar o `#` na linha inteira. A cor `#ff0000` tem um, e não é comentário.

## 68 Um padrão lido por partes

Um padrão comprido assusta, mas se lê da esquerda para a direita. Este separa um horário escrito com ou sem espaços:

    local p = "^(%d+)%s*:%s*(%d+)$"
    print(("7 : 30"):match(p))         --> 7    30

| parte | o que ela pede |
| `^` | o começo do texto |
| `(%d+)` | um ou mais algarismos, guardados |
| `%s*:%s*` | dois-pontos, com ou sem espaços em volta |
| `(%d+)` | mais algarismos, guardados |
| `$` | o fim do texto |

[desenho padrao_partes] Cada pedaço do padrão explica um pedaço do texto.

Se qualquer parte falhar, o resultado inteiro é `nil`:

    print(("7h30"):match(p))           --> nil

Os padrões do Lua são menores que as expressões regulares: não têm "isto ou aquilo" nem repetição de grupos. Quando fazem falta, usa-se mais de um padrão, ou a biblioteca LPeg.

Onde se erra: montar tudo de uma vez. Teste um pedaço, e depois acrescente o seguinte.

## 69 Uma tabela no lugar de vários if

Do arquivo só saem textos. Para transformar `"7"` em número e `"sim"` em `true`, o caminho mais curto é uma tabela.

Uma tabela faz o papel de uma escada de `if`. Quando a decisão é só "este valor vira aquele", a tabela é mais curta e mais fácil de aumentar:

    local meses = { jan = 1, fev = 2, mar = 3 }
    print(meses.fev)                 --> 2

Com valores que podem ser `false`, pergunte `~= nil`:

    local logicos = { sim = true, ["não"] = false }
    print(logicos["não"] ~= nil)     --> true
    print(logicos["azul"] ~= nil)    --> false

[desenho tipos] Primeiro a tabela, depois o `tonumber`. O que ninguém reconhece continua texto.

O `tonumber` entende também outras formas de número:

    print(tonumber("0x10"))          --> 16
    print(tonumber("1e3"))           --> 1000.0
    print(tonumber(" 42 "))          --> 42

Onde se erra: converter o que não devia. O CEP `"01310"` vira 1310, e o zero da frente se perde. Um número de telefone ou de documento é um texto.

## 70 Uma variável que aponta para o lugar

Uma linha entre colchetes, como `[janela]`, abre uma seção, e o que vem depois vai para dentro dela.

Como uma variável guarda o caminho até a tabela, e não uma cópia, dá para usá-la como um dedo que aponta. O que for guardado por ela aparece na tabela de verdade:

    local casa = { sala = {}, cozinha = {} }
    local aqui = casa.sala
    aqui.sofa = 1
    aqui = casa.cozinha
    aqui.fogao = 1
    print(casa.sala.sofa, casa.cozinha.fogao)    --> 1    1

[desenho dedo] O dedo muda de lugar. As tabelas ficam onde estão.

Mudar o dedo de lugar não muda as tabelas.

Essa é uma ideia comum em leitores de arquivos: uma variável guarda "em que situação estou", e cada linha é entendida de acordo com ela.

O tipo de arquivo deste projeto existe de verdade. Chama-se INI, e muitos programas ainda o usam.

Onde se erra: a mesma seção aparecer duas vezes. Com `config[secao] = {}`, a segunda apaga a primeira. O remédio é o `or`: `config[secao] or {}`.

## 71 Reconhecer sem guardar

Um valor com vírgulas é uma lista, como em `cores = azul, verde`.

O que está fora dos parênteses precisa casar, mas não é devolvido. É assim que se pula o que não interessa:

    print(("preço: 30 reais"):match("preço:%s*(%d+)"))   --> 30

Sem nenhum parêntese, o `match` devolve tudo o que casou. Com um ou mais, só as capturas.

O Lua não tem uma função de dividir textos. O `gmatch` com um conjunto negado faz isso:

    local partes = {}
    for p in ("a/b/c"):gmatch("[^/]+") do partes[#partes + 1] = p end
    print(#partes, partes[3])          --> 3    c

[desenho separar] Tudo o que não é barra vai para um pedaço.

Onde se erra: contar com os pedaços vazios. Em `"a,,b"`, o `[^,]+` pula o do meio e dá dois itens. Se o vazio importar, use a ideia da seção 65, com `*` e uma vírgula a mais no fim.

## 72 Mensagens que ajudam

Uma boa mensagem de erro diz onde, o que há de errado e, se der, o que era esperado. Quem vai lê-la muitas vezes é você mesmo, meses depois.

O `string.format` ajuda quando há várias partes. O `%q` põe aspas, o que deixa ver um texto vazio ou com espaços:

    local msg = string.format("linha %d: não entendi %q", 3, "vol ")
    print(msg)               --> linha 3: não entendi "vol "

[desenho linha_do_erro] A mensagem que diz a linha poupa a procura.

Um leitor desses devolve `nil` e o motivo, porque um arquivo mal escrito é um problema do arquivo, e não um defeito do programa. Quem chamou decide se para, se avisa ou se usa os valores de fábrica.

Numere as linhas antes de jogar fora as vazias. Na outra ordem, o número não bate com o do editor.

Onde se erra: parar no primeiro erro sempre. Em um arquivo grande, vale a pena juntar todos em uma lista e mostrar de uma vez.

## 73 Copiar ou consultar

O que o arquivo não disser vem dos valores de fábrica.

Dá para copiar os que faltam para a configuração. Outro caminho é o `__index`:

    local fabrica = { som = true, volume = 5 }
    local minha = setmetatable({ som = false }, { __index = fabrica })
    print(minha.som, minha.volume)       --> false    5

[desenho fabrica] A pessoa só desligou o som. O volume vem da lua de trás.

O `__index` não tem o problema do `false`, porque só é consultado quando a chave não existe.

Qual usar? Com a cópia, a tabela fica completa, e um `pairs` mostra tudo. Com o `__index`, ela guarda só o que a pessoa mudou, o que é bom na hora de gravar o arquivo de volta:

    for chave in pairs(minha) do print(chave) end     --> som

Onde se erra: completar ao contrário, percorrendo a configuração e não os valores de fábrica. O que falta não aparece no laço, justamente por faltar.

## 74 Ida e volta

Um dos testes mais úteis que existem é gravar, ler de novo e ver se nada mudou.

[desenho ida_volta] Se o que volta é igual ao que foi, os dois lados estão certos. 

A ordem do `pairs` pode mudar de uma execução para outra. Se o arquivo fosse gravado assim, cada gravação o embaralharia, e ferramentas como o git mostrariam mudanças que não existem.

Percorrer em ordem é um costume que vale guardar em uma função:

    local function em_ordem(t)
        local chaves = {}
        for k in pairs(t) do chaves[#chaves + 1] = k end
        table.sort(chaves)
        return chaves
    end
    print(table.concat(em_ordem({ c = 1, a = 1, b = 1 }), " "))
    --> a b c

Para gravar de verdade, abra o arquivo com `"w"`, de "write". O `os.tmpname` inventa um nome para um arquivo de teste:

    local config = { nome = "Sala" }
    local nome = os.tmpname()
    do
        local arquivo <close> = assert(io.open(nome, "w"))
        arquivo:write("nome = " .. config.nome .. "\n")
    end
    for linha in io.lines(nome) do print(linha) end    --> nome = Sala
    os.remove(nome)

Onde se erra: ordenar chaves de tipos misturados. O `sort` não sabe comparar `1` com `"a"`, e para com um erro.
