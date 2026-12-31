# Um Python em miniatura

O projeto final é um interpretador pequeno, que lê um programa e o executa. As etapas são as mesmas do Python de verdade, e cada seção também mostra como espiar as dele.

## +73 O caminho do texto ao resultado

O mini Python entende inteiros, contas, comparações, variáveis, `print`, `while` e `if`, com blocos por recuo. Isto já é um programa para ele:

[desenho programa] Um programa e o que ele mostra. O mesmo texto roda também no Python de verdade.

Nenhum passo é grande. O texto muda de forma quatro vezes até virar resultado:

[desenho etapas] Cada etapa recebe o que a anterior deixou pronto.

| Etapa | O que faz | Seção | No Python de verdade |
| cortar | separa o texto em peças | 73 | `tokenize` |
| montar | descobre quem é feito primeiro | 74 e 75 | `ast` |
| gerar | escreve instruções simples | 76 | `dis` |
| executar | segue as instruções, uma por uma | 77 a 79 | um laço escrito em C |

Os módulos da última coluna mostram o trabalho do Python em cada etapa. Vale abrir o modo interativo e experimentar.

Onde se erra: querer fazer tudo em uma etapa só. Funciona para uma conta, e desmorona no primeiro laço, que precisa voltar atrás.

## 73 Cortar o texto em peças

Para o computador, o programa é uma fila de letras. A primeira etapa, a *análise léxica*, junta as letras em peças, os *tokens*. O módulo `tokenize` mostra os do Python:

    import io
    import tokenize

    texto = "x=10+y"
    pecas = tokenize.generate_tokens(io.StringIO(texto).readline)
    [p.string for p in pecas if p.string.strip()]
    # ['x', '=', '10', '+', 'y']

[desenho pecas] Espaços e letras deixam de importar. As próximas etapas só veem peças.

A regra é pegar sempre a peça mais comprida que servir: `==` é uma peça, e não duas. Uma expressão regular faz esse corte, mas nela isso não é automático. Vale a primeira opção que der certo, e por isso a ordem importa:

    import re

    re.findall(r"<|<=", "a <= b")        # ['<']
    re.findall(r"<=|<", "a <= b")        # ['<=']

Onde se erra: esquecer que o `findall` ignora o que não reconhece. Em `a $ b`, o `$` some em silêncio. Um interpretador sério reclamaria.

## 74 Montar a árvore

A árvore diz quem é feito primeiro, sem precisar de parênteses: o que está mais fundo. O módulo `ast` mostra a do Python:

    import ast

    arvore = ast.parse("10 - 3 - 2", mode="eval").body
    type(arvore).__name__                # 'BinOp'
    ast.unparse(arvore.left)             # '10 - 3'
    arvore.right.value                   # 2

[desenho arvore_da_esquerda] A conta 10 - 3 fica embaixo, à esquerda. Ela é feita antes.

Quem monta lê as peças da esquerda para a direita. A cada sinal novo, a árvore feita até ali vira o lado esquerdo de uma maior. Por isso contas seguidas se agrupam pela esquerda.

A potência é a exceção, e agrupa pela direita:

    2 ** 3 ** 2                          # 512
    (2 ** 3) ** 2                        # 64

Com a árvore pronta, já daria para calcular: uma função recursiva resolve os dois lados e junta. O Python faz diferente, e as próximas seções mostram como.

Onde se erra: testar só com somas. Na soma, trocar os lados não muda o resultado, e o defeito passa.

## 75 A multiplicação primeiro

`2 + 3 * 4` é 14, e não 20. O truque se chama *descida recursiva*: cada nível de precedência é uma função, e cada uma chama a seguinte. Quanto mais fundo o nível, mais cedo a conta é feita.

[desenho niveis] A soma junta termos. Cada termo junta multiplicações. O valor pode ser um parêntese, que recomeça.

    import ast

    soma = ast.parse("2 + 3 * 4", mode="eval").body
    ast.unparse(soma.right)              # '3 * 4'
    vezes = ast.parse("(2 + 3) * 4", mode="eval").body
    ast.unparse(vezes.left)              # '2 + 3'

Os parênteses fecham o círculo. `valor`, o nível mais fundo, chama `soma`, o mais alto. Assim cabe uma conta inteira dentro de outra.

Para acrescentar as comparações, basta um nível a mais por cima, que chama `soma`.

O Python usa hoje outra técnica, o *PEG*, gerada a partir de um arquivo de gramática. A ideia de níveis é a mesma.

Onde se erra: tentar resolver tudo com uma função e uma tabela de `if`. Com uma função por nível, cada uma fica com três ou quatro linhas.

## 76 Da árvore para as instruções

O Python não calcula andando pela árvore. Ele a transforma em uma lista de instruções simples, o *bytecode*. São elas que ficam nos arquivos `.pyc` da pasta `__pycache__`.

Uma conta precisa dos dois números prontos. Então a ordem é: o lado esquerdo, o lado direito e, por último, a conta.

[desenho pos_ordem] Os filhos antes do pai. A ordem das visitas é a ordem das instruções.

Essa ordem dispensa os parênteses, porque `2 3 4 * +` só pode ser lido de um jeito. O módulo `dis` mostra as instruções do Python:

    import dis

    def conta(a, b):
        return a * b + 1

    nomes = [i.opname for i in dis.get_instructions(conta)]
    nomes.count("BINARY_OP")             # 2

Rode `dis.dis(conta)` para ver tudo: ele carrega `a` e `b`, multiplica, carrega o 1 e soma. Os nomes das instruções mudam de uma versão do Python para outra.

Onde se erra: achar que o Python não é compilado. Ele é, para bytecode, e quem executa o bytecode é um programa escrito em C.

## 77 A máquina de pilha

O laço que lê uma instrução, faz o que ela pede e passa à próxima é o coração do Python. As instruções não dizem onde estão os números, porque eles estão sempre no alto de uma *pilha*: o último a entrar é o primeiro a sair.

[desenho maquina_de_pilha] A conta 2 + 3 * 4. Cada instrução mexe só no alto da pilha.

Uma conta tira dois valores e põe um. Como o lado direito entrou por último, ele sai primeiro:

    pilha = [10, 3]
    direita = pilha.pop()
    esquerda = pilha.pop()
    esquerda - direita                   # 7

Uma tabela de funções evita uma escada de `if`, com um sinal em cada degrau:

    import operator

    contas = {"+": operator.add, "-": operator.sub}
    contas["-"](10, 3)                   # 7

Cada chamada de função tem a sua pilha de valores. A pilha de chamadas, a que estoura no `RecursionError`, é outra.

Onde se erra: deixar valores sobrando. No fim de cada linha do programa, a pilha deve estar vazia.

## 78 Onde moram as variáveis

Guardar e ler são duas instruções a mais: uma tira do alto da pilha e guarda em um nome, e a outra lê o nome e empilha. No nível do arquivo, os nomes ficam mesmo em um dicionário:

    x = 5
    globals()["x"]                       # 5
    globals()["y"] = 9
    y                                    # 9

[desenho guardar_e_ler] `x = x + 1`: o `x` é lido antes de ser trocado, e por isso funciona.

Dentro de uma função é diferente. Os nomes viram posições em uma lista, o que é mais rápido, e as instruções também são outras:

    import dis

    def f(a):
        return a + x

    nomes = {i.opname for i in dis.get_instructions(f)}
    "LOAD_GLOBAL" in nomes                               # True
    any(n.startswith("LOAD_FAST") for n in nomes)        # True

O Python decide isso ao compilar: se a função atribui a um nome, ele é local na função inteira. Vem daí o `UnboundLocalError` da seção 6.

Onde se erra: ler um nome que não existe. Com um dicionário, sai um `KeyError`. O Python o transforma em um `NameError`, com uma mensagem melhor.

## 79 Laços viram saltos

Para a máquina, não há blocos. Há uma lista de instruções e uma posição, e `if`, `while` e `for` viram *saltos*, que trocam essa posição.

[desenho saltos] Dois saltos fazem um laço: um para sair, quando a condição é falsa, e um para voltar.

Quando o salto de saída é escrito, ainda não se sabe onde o laço acaba. Deixa-se um buraco, que é preenchido no fim. Os compiladores chamam isso de *backpatching*.

`break` é um salto para o fim, e `continue`, um salto para o começo. No Python de verdade:

    import dis

    def f(n):
        while n:
            n -= 1

    nomes = [i.opname for i in dis.get_instructions(f)]
    any("JUMP_BACKWARD" in n for n in nomes)     # True

Onde se erra: preencher o buraco antes de escrever o salto de volta. O destino fica uma casa antes do certo, em cima do próprio salto, e o laço nunca acaba.

## 80 O que você construiu

Um texto entra, e sai um programa rodando. O Python deixa fazer as duas metades separadas. `compile` corta em peças, monta a árvore e gera as instruções. `exec` as entrega à máquina:

    codigo = compile("x = 6 * n", "exemplo", "exec")
    nomes = {"n": 7}
    exec(codigo, nomes)
    nomes["x"]                           # 42
    type(codigo).__name__                # 'code'

Os blocos usam a recursão. Um `while` contém um bloco, que contém comandos, e um deles pode ser outro `while`. É por isso que dá para pôr um laço dentro do outro sem nenhum cuidado a mais.

[desenho bloco_no_bloco] Um bloco tem comandos. Um comando pode ter um bloco.

O `if` é um `while` sem o salto de volta. Muito do que esta apostila mostrou aparece em um interpretador:

| Peça | Onde rever |
| `match` com listas, para reconhecer cada comando | seção 43 |
| funções guardadas em um dicionário | seção 77 |
| `*pecas` para juntar e espalhar | seções 1 e 3 |

Se quiser ir além, da ideia mais fácil para a mais difícil:

- aceitar `<=` e `!=`
- o `else`: um salto no fim do bloco do `if`, por cima do outro bloco
- textos entre aspas
- funções: cada chamada precisa dos próprios nomes e de um lugar para voltar

Para ler mais, há o código do próprio Python, que é aberto, e o livro *Crafting Interpreters*, de Robert Nystrom, de leitura livre na internet, em inglês.

Onde se erra: parar por aqui. Escolha algo pequeno que você queira que exista, e escreva em Python.
