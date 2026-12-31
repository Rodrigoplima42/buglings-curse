# Primeiros passos

Mostrar algo na tela, guardar valores e fazer contas. É pouco, e já dá para escrever programas que respondem perguntas.

## +1 Escrever e rodar

Um programa em Ruby é um arquivo de texto com nome terminado em `.rb`. Você o escreve em qualquer editor e pede ao Ruby que o rode, no terminal, com `ruby oi.rb`.

[desenho rodar] O Ruby lê o arquivo de cima para baixo e faz cada linha na hora.

Para experimentar uma ideia sem criar arquivo, há o `irb`. Ele fica esperando, roda cada linha que você digita e mostra quanto ela vale. É o melhor companheiro para ler esta apostila: digite os exemplos e mude os números.

O curso pede o Ruby 3.4 ou mais novo. O comando `ruby -v` diz qual é o seu.

Onde se erra: editar o arquivo e esquecer de salvar. O Ruby roda o que está no disco, e não o que está na tela do editor.

## 1 Mostrar algo na tela

O `puts` mostra um valor e pula para a linha de baixo:

    puts "bom dia"   # bom dia
    puts 42          # 42
    puts 2 + 3       # 5

[desenho puts_na_tela] O que está entre aspas aparece como foi escrito. Uma conta é feita antes.

Um texto fica entre aspas, e um número, não. Sem aspas, o Ruby lê a palavra como o nome de algo que você criou antes:

    puts bom_dia     # NameError

O nome vem de "put string", pôr um texto. Os parênteses são opcionais: `puts("oi")` e `puts "oi"` fazem o mesmo, e aqui o costume é não usá-los.

O que vem depois de `#` é um comentário, um recado para pessoas. O Ruby o ignora.

Onde se erra: esquecer uma das aspas. O Ruby continua lendo o programa como se fosse texto, e reclama só no fim.

## 2 `puts`, `print` e `p`

São três jeitos de mostrar:

| Método | O que faz |
| `puts` | mostra e pula de linha |
| `print` | mostra e fica na mesma linha |
| `p` | mostra como se escreve no código |

A diferença do `p` aparece nos textos, que saem com as aspas:

    puts "10"     # 10
    p "10"        # "10"
    p 10          # 10
    p [1, 2]      # [1, 2]

Por isso ele é ótimo para investigar: deixa ver se algo é um número ou um texto que parece número. Com uma lista, o `puts` mostra um item em cada linha, e o `p`, a lista inteira.

Dentro de aspas duplas, `\n` também pula de linha.

    puts "um\ndois"

    # um
    # dois

Onde se erra: usar `print` várias vezes e estranhar que tudo sai colado.

## 3 Variáveis

O sinal `=` guarda o valor da direita no nome da esquerda:

    cidade = "Recife"
    cidade           # "Recife"
    cidade = "Natal"
    cidade           # "Natal"

[desenho plaquinha] A variável é uma plaquinha amarrada ao valor. Guardar outro é mudar o barbante de lugar.

A variável nasce quando recebe o primeiro valor. Depois, pode trocar quantas vezes for preciso, e até de tipo.

Os nomes ficam em minúsculas, com `_` entre as palavras: `nome_do_aluno`. Um nome com maiúscula é outra coisa, uma *constante*, feita para não mudar:

    LIMITE = 10
    LIMITE           # 10

Onde se erra: usar a variável antes da linha que a cria. O Ruby lê de cima para baixo.

## 4 Interpolação

Entre `#{` e `}` cabe qualquer código. O Ruby faz a conta e põe o resultado no texto:

    preco = 4
    "Dois custam #{preco * 2} reais"   # "Dois custam 8 reais"

[desenho lacuna] A lacuna no texto é preenchida com o resultado da conta.

Aspas simples não fazem isso, e também não entendem `\n`:

    puts 'a\nb #{preco}'               # a\nb #{preco}

Dá para juntar textos com `+`, mas a interpolação costuma ficar mais clara, e converte os números sozinha.

As aspas simples ajudam quando o texto tem aspas duplas dentro:

    puts 'ele disse "oi"'              # ele disse "oi"

Onde se erra: escrever `${nome}`, como no JavaScript, ou `{nome}`, como no Python.

## 5 Mudar o valor de uma variável

Em `x = x + 1`, o Ruby primeiro calcula o lado direito, com o valor antigo, e só depois guarda. Não é uma igualdade, como na matemática: é uma ordem.

    pontos = 10
    pontos = pontos * 3
    pontos           # 30

É tão comum que há uma forma curta para cada conta:

    pontos -= 5
    pontos           # 25
    pontos /= 5
    pontos           # 5

O Ruby não tem o `++` de outras linguagens.

Onde se erra: escrever uma conta sozinha e achar que ela muda a variável.

    pontos + 1       # 6
    pontos           # 5

## 6 A ordem das contas

É a da escola: potências, depois multiplicação e divisão, depois soma e subtração. Parênteses passam na frente de tudo.

    2 + 3 * 4        # 14
    (2 + 3) * 4      # 20
    2 ** 3           # 8
    10 - 3 - 2       # 5

[desenho ordem_das_contas] A mesma conta, com e sem parênteses. O que está mais embaixo é feito primeiro.

O `**` é a potência: 2 multiplicado por ele mesmo 3 vezes. As contas do mesmo nível andam da esquerda para a direita.

Na dúvida, use parênteses mesmo quando não são necessários. Quem lê não precisa lembrar da regra.

Onde se erra: confiar no resultado sem olhar. O programa não avisa nada, porque para ele a conta estava certa. Confira com um caso que você saiba de cabeça.
