# Juntando tudo

Como nasce um padrão grande, peça por peça, e uma folha com todos os símbolos para ter à mão.

## 40 O registro do servidor

Ninguém escreve um padrão longo de uma vez. Comece por um pedaço que já ache algo, confira e acrescente o seguinte. Quando parar de achar, a culpa é do último pedaço.

Um servidor anota o que faz, uma linha por vez: a data, a hora, o tipo entre colchetes e a mensagem. Queremos a hora e a mensagem dos erros.

[desenho colunas] Cada peça do padrão cuida de uma coluna. As duas com cercado são as que interessam.

Descrever colunas é mais fácil dizendo o que não há nelas. Uma palavra sem espaços é `\S+`:

    registro = """\
    2026-12-24 08:15:02 [INFO] iniciando
    2026-12-24 08:15:09 [ERRO] disco cheio (95%)
    2026-12-24 08:16:40 [INFO] corrigido: [ERRO] do disco"""
    re.findall(r"(?m)^\S+ (\S+) \[ERRO\] (.+)$", registro)
    # [('08:15:09', 'disco cheio (95%)')]

A terceira linha fala de um `[ERRO]`, mas é do tipo INFO. O `^` e as duas colunas antes dele é que não deixam o padrão se enganar.

E lembre que há vida fora da regex. Se as colunas são simples, separar basta. Para JSON, CSV e HTML, use os módulos que já existem. Regex é para textos sem um dono do formato.

    "ana 27 recife pe".split(" ", 2)    # ['ana', '27', 'recife pe']

Onde se erra: parar de testar cedo. Junte à lista de testes cada texto que já enganou o padrão, como aquela terceira linha.

## +41 Todos os símbolos em uma folha

Tudo o que apareceu até aqui, para consultar. As cores são as mesmas dos exemplos.

[desenho cores] Cada papel tem a sua cor, no código e nos desenhos.

| Um símbolo | O que aceita |
| `.` | qualquer um, menos o fim de linha |
| `[abc]` e `[a-z]` | um da lista ou da faixa |
| `[^abc]` | um que não esteja na lista |
| `\d` `\w` `\s` | algarismo; letra, algarismo ou `_`; espaço |
| `\D` `\W` `\S` | o contrário de cada um |

| Quantas vezes | O que quer dizer |
| `?` `*` `+` | zero ou uma; zero ou mais; uma ou mais |
| `{3}` `{2,4}` `{2,}` | exatas; de tanto a tanto; no mínimo |
| `+?` `*?` | as mesmas, levando o mínimo |
| `++` `*+` | as mesmas, sem devolver nada |

| Um lugar | Onde fica |
| `^` `$` | começo e fim do texto, ou da linha com `(?m)` |
| `\A` `\Z` | começo e fim do texto, sempre |
| `\b` `\B` | borda de palavra; onde não é borda |

| Grupos e condições | O que fazem |
| `(...)` | junta e guarda |
| `(?:...)` | junta e não guarda |
| `(?P<nome>...)` | guarda com um nome |
| `\1` e `(?P=nome)` | o mesmo texto que o grupo guardou |
| `(?=...)` `(?!...)` | só se vier depois; só se não vier |
| `(?<=...)` `(?<!...)` | só se vier antes; só se não vier |
| `(?i)` `(?m)` `(?s)` `(?x)` | opções, no começo do padrão |
