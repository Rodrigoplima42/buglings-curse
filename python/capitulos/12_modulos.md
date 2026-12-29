# Módulos e arquivos

O Python já vem com muita coisa pronta. Basta importar. E os dados podem ir para um arquivo e estar lá quando o programa abrir de novo.

## 93 `import`: usar o que já existe

O Python vem com muitos módulos prontos. Para usar um, importe-o no começo do arquivo, e chame o que há nele com um ponto:

    import math

    math.sqrt(81)   # 9.0

[desenho modulo] O nome antes do ponto é o módulo. O de depois é algo que está dentro dele.

Um módulo é um arquivo `.py`. O `import` roda esse arquivo uma vez e dá acesso ao que há nele por um nome. O ponto deixa claro de onde vem cada coisa e evita que nomes iguais de módulos diferentes se choquem.

    import calendar
    from statistics import mean

    calendar.isleap(2028)   # True
    mean([7, 8, 9])         # 8

O segundo jeito traz só um nome, e ele é usado sem o ponto.

O Python vem com uma biblioteca grande: datas, arquivos, estatística, internet. Antes de escrever algo comum, vale procurar se já existe. O que não vem junto se instala com o `pip`.

Onde se erra: dar ao seu arquivo o nome de um módulo, como `random.py`. O `import` acha o seu primeiro, e nada do que você esperava está lá.

## 94 Ler e gravar arquivos

A função `open` abre um arquivo: `"w"` para gravar e `"r"` para ler. O que você grava pode ficar na memória até o arquivo ser fechado. Com `with`, ele é fechado sozinho no fim do bloco, mesmo se der erro:

    with open("nomes.txt", "w", encoding="utf-8") as arquivo:
        arquivo.write("Ana")

[desenho arquivo] Fechar é o que garante a última viagem da memória para o disco.

Gravar no disco é lento, então o Python junta o que você escreve na memória e grava de uma vez. Fechar o arquivo garante que tudo foi para o disco. Enquanto está aberto, outra leitura pode não achar nada.

O `with` cuida disso: ao sair do bloco, por qualquer motivo, o arquivo é fechado. É como um `try` com `finally` já pronto.

    with open("lista.txt", "a", encoding="utf-8") as arquivo:
        arquivo.write("café\n")

    with open("lista.txt", encoding="utf-8") as arquivo:
        for linha in arquivo:
            print(linha.strip())   # café

O `"a"` acrescenta no fim. O `write` não pula linha sozinho, daí o `\n`. E dizer o `encoding` evita acentos trocados em outro computador.

Onde se erra: o `"w"` apaga o conteúdo anterior assim que o arquivo é aberto, mesmo que nada seja escrito.

## 95 JSON: dados em forma de texto

JSON é o formato mais usado para trocar dados entre programas. O módulo `json` faz os dois caminhos: `json.dumps(dados)` vai de um valor do Python para um texto, e `json.loads(texto)` volta.

[desenho json_ponte] À esquerda, um dicionário. À direita, um texto. Parecidos, mas de tipos diferentes.

Um arquivo ou uma resposta da internet é só uma sequência de caracteres. Para usar os dados, é preciso transformá-los em dicionários e listas. O JSON é a convenção para escrever essas estruturas como texto.

    import json

    json.dumps({"ok": True, "obs": None})   # '{"ok": true, "obs": null}'
    json.loads("[1, 2.5]")                  # [1, 2.5]

O `s` de `dumps` e `loads` é de string. As versões sem ele, `dump` e `load`, trabalham direto com um arquivo.

O JSON não é Python: usa `true`, `false` e `null`, só aceita aspas duplas e não permite vírgula depois do último item. Na ida, uma tupla vira lista, e toda chave vira texto.

Onde se erra: trocar a direção. Se o resultado é um texto cheio de barras e aspas, um texto foi convertido em texto outra vez.
