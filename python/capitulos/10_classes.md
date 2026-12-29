# Classes

Uma classe junta os dados e as funções que trabalham com eles. É como criar um tipo seu, feito sob medida para o problema.

## 76 Classe e objeto

Uma classe é um molde para criar objetos. O `__init__` roda quando um objeto é criado e guarda os dados nele. O primeiro parâmetro, `self`, é o próprio objeto, e o Python o passa sozinho.

O objeto é o que sai do molde. Ele junta dados e as funções que trabalham com eles. Você já usa vários: um texto é um objeto da classe `str`.

    class Contador:
        def __init__(self, inicio):
            self.valor = inicio

    voltas = Contador(10)
    voltas.valor   # 10

[desenho molde] Um molde, quantos objetos você quiser. Cada um guarda os próprios dados.

Ao chamar a classe, o Python cria um objeto vazio e chama o `__init__`, passando esse objeto como primeiro valor, antes dos seus. É nele que se guardam os dados.

`self` é só um nome, mas todos usam esse, e vale a pena seguir.

Onde se erra: esquecer o `self` na linha do `__init__`. Sem ele não há lugar para o objeto, e a conta não fecha: você passa um valor, e o Python diz que recebeu dois.

## 77 Atributos

Só o que é guardado em `self` continua no objeto. Uma variável comum some quando o método acaba.

Um atributo é um dado guardado no objeto, com um ponto. Cada objeto tem os seus, e `vars` mostra todos:

    class Aluno:
        def __init__(self, nome):
            self.nome = nome
            self.faltas = 0

    ana = Aluno("Ana")
    ana.faltas += 1
    vars(ana)   # {'nome': 'Ana', 'faltas': 1}

Um atributo não precisa vir de um parâmetro: as faltas começam em zero para todo mundo.

Sem o `self`, o nome é uma variável local do método, como em qualquer função, e desaparece no fim dele. O parâmetro e o atributo podem ter o mesmo nome, mas são duas coisas.

Onde se erra: esquecer o `self` na hora de guardar não dá erro ali. O `AttributeError` só aparece quando alguém tenta ler o que nunca foi guardado.

## 78 Métodos e o `self`

Um método é uma função de dentro da classe. Para usar os dados do objeto, ele passa sempre por `self`.

Quando você escreve `objeto.metodo()`, o Python acha a função na classe e passa o objeto como primeiro valor. As duas últimas linhas fazem o mesmo:

    class Lampada:
        def __init__(self):
            self.acesa = False

        def alternar(self):
            self.acesa = not self.acesa

    quarto = Lampada()
    quarto.alternar()
    Lampada.alternar(quarto)
    quarto.acesa   # False

É assim que um método escrito uma vez serve a todos os objetos: o `self` diz de qual deles se trata.

Um nome sem `self` é procurado na função e depois no arquivo, nunca no objeto. O Python não supõe que você queria o atributo, e por isso dá `NameError`. Em Java e C++, o objeto pode ficar subentendido. Aqui, é sempre explícito.

## 79 Atributos da classe

O que é criado direto na classe, fora do `__init__`, é um só para todos os objetos. O que é criado com `self` no `__init__` é de cada um.

Ao ler um atributo, o Python olha primeiro no objeto e, se não achar, na classe. Ao atribuir, ele guarda sempre no objeto:

    class Carro:
        rodas = 4

    a = Carro()
    b = Carro()
    a.rodas = 3
    b.rodas   # 4

A atribuição criou um atributo só do `a`, que encobre o da classe. O `b` continua lendo o de todos.

[desenho atributo_classe] O `a` tem o próprio valor. O `b` não tem, e por isso lê o da classe.

Com uma lista na classe é outra história. Um `append` não atribui nada: ele altera a lista que existe, e ela é uma só.

Atributos de classe são bons para o que é igual em todos e não muda, como uma taxa ou um limite. Tudo o que varia de um objeto para outro, principalmente listas e dicionários, deve nascer no `__init__`.

## 80 `__str__` e os métodos especiais

Se a classe tem o método `__str__`, o `print` o usa para mostrar o objeto. Sem ele, aparece algo como `<__main__.Horario object at 0x7f...>`.

    class Horario:
        def __init__(self, hora, minuto):
            self.hora = hora
            self.minuto = minuto

        def __str__(self):
            return f"{self.hora}h{self.minuto:02}"

    print(Horario(19, 30))   # 19h30

Nomes com dois `_` de cada lado são combinados com a linguagem. Quando você escreve `len(x)`, o Python chama `x.__len__()`. Quando compara com `==`, chama `__eq__`. Assim, os seus objetos passam a funcionar com o que já existe.

    class Caixa:
        def __init__(self, itens):
            self.itens = itens

        def __len__(self):
            return len(self.itens)

    len(Caixa(["bola", "corda"]))   # 2

O `__str__` responde à pergunta "como você aparece para uma pessoa?". Ele vale para o `print`, para `str()` e para as chaves de uma f-string.

Onde se erra: ele deve devolver um texto com `return`, e não fazer um `print`. Outro engano é o nome com um `_` só de cada lado: vira um método comum, que ninguém chama.

## 81 `@dataclass`: classes de dados

Para uma classe que é só um conjunto de dados, o `@dataclass` escreve o `__init__` e a comparação por você. Basta listar os campos, com o tipo de cada um. O `@` vai em uma linha própria, logo acima da classe.

O `@dataclass` lê os campos listados e escreve métodos para você: o `__init__`, que recebe e guarda cada um, o `__repr__`, que mostra o objeto de forma legível, e o `__eq__`, que compara campo por campo.

    from dataclasses import dataclass

    @dataclass
    class Moeda:
        nome: str
        centavos: int = 0

    Moeda("real")   # Moeda(nome='real', centavos=0)

Em uma classe comum, `==` só dá `True` para o mesmo objeto. Dois objetos com os mesmos dados são considerados diferentes, até alguém dizer como compará-los.

Os tipos são anotações para quem lê e para as ferramentas. O Python não os confere ao rodar.

Onde se erra: um campo com lista vazia como padrão é recusado, para ela não ser compartilhada. O certo é `field(default_factory=list)`.

## 82 `@property`: valores calculados

Com `@property` acima, um método é usado sem parênteses, como se fosse um atributo. O valor é calculado na hora, e nunca fica desatualizado.

Se um dado pode ser calculado a partir de outros, guardá-lo é criar duas versões da verdade: quando um muda, o outro fica velho. Uma propriedade faz a conta a cada leitura, e está sempre certa.

    class Temperatura:
        def __init__(self, celsius):
            self.celsius = celsius

        @property
        def fahrenheit(self):
            return self.celsius * 9 / 5 + 32

    Temperatura(100).fahrenheit   # 212.0

Para quem usa, parece um dado comum. Isso permite trocar um atributo por uma conta sem mudar o resto do programa.

Onde se erra: chamá-la com parênteses, o que tenta chamar o resultado. E, do jeito acima, ela só pode ser lida: atribuir dá `AttributeError`. Se a conta for demorada, prefira um método comum, para ficar claro que há trabalho ali.

## 83 Herança

Uma classe pode partir de outra e ganhar tudo o que ela tem. O nome da outra vai entre parênteses, como em `class Moto(Veiculo):`.

A herança diz que um tipo é um caso particular de outro: uma moto é um veículo. Quando o Python não acha um método na classe do objeto, procura na de cima. Isso vale para o `__init__` também.

    class Veiculo:
        def ligar(self):
            return "vrum"

    class Moto(Veiculo):
        pass

    Moto().ligar()                # 'vrum'
    isinstance(Moto(), Veiculo)   # True

[desenho heranca] A `Moto` não tem `ligar`, então o Python sobe e acha em `Veiculo`.

A classe de cima não ganha nada: os métodos novos ficam só na de baixo.

Antes de herdar, faça a pergunta "é um?". Um carro é um veículo, mas um carro tem um motor. No segundo caso, guarde o motor em um atributo, em vez de herdar dele.

Onde se erra: sem os parênteses e o nome, são duas classes sem relação, por mais parecidas que sejam.

## 84 `super()`: aproveitar a classe de cima

Se a classe de baixo tem o próprio `__init__`, o da classe de cima não roda sozinho. Chame-o com `super()`:

    class Conta:
        def __init__(self, dono):
            self.dono = dono

    class Poupanca(Conta):
        def __init__(self, dono, taxa):
            super().__init__(dono)
            self.taxa = taxa

    Poupanca("Ana", 5).dono   # 'Ana'

Quando a classe de baixo tem um método com o mesmo nome, ele substitui o da de cima, por inteiro. O `super()` dá acesso à versão substituída, para acrescentar em vez de refazer. Vale para qualquer método:

    class Cafe:
        def nome(self):
            return "café"

    class CafeComLeite(Cafe):
        def nome(self):
            return super().nome() + " com leite"

    CafeComLeite().nome()   # 'café com leite'

No `__init__` isso é quase obrigatório. É nele que a classe de cima cria os atributos dela, e sem essa chamada eles não existem. O costume é fazê-la na primeira linha.

Onde se erra: passar `self` para o método chamado com `super()`. Ele já vai sozinho. E é preciso passar os outros valores que a classe de cima espera.

## 85 Polimorfismo

Se vários objetos têm um método com o mesmo nome, dá para chamá-lo sem saber de que classe é cada um. A classe de baixo pode trocar um método da de cima: basta escrever outro com o mesmo nome.

Polimorfismo é tratar objetos diferentes do mesmo jeito. Quem chama só diz o que quer, e cada objeto responde à sua maneira. É o que evita uma fila de `if` perguntando a classe de cada um.

    class Pix:
        def taxa(self):
            return 0

    class Cartao:
        def taxa(self):
            return 3

    [forma.taxa() for forma in (Pix(), Cartao())]   # [0, 3]

[desenho polimorfismo] A pergunta é a mesma. Quem responde é o objeto.

Repare que as duas classes não têm nenhuma relação. O Python só confere se o método existe, na hora de chamar. É a ideia do pato: se anda e grasna como um pato, serve.

Onde se erra: com herança, um método escrito com outro nome não substitui o de cima. Nada avisa: roda a versão herdada, e o resultado sai diferente do esperado.

## 86 `Enum`: opções fixas

Para um conjunto fixo de opções, use um `Enum`. Cada opção tem um nome e um valor, e não é igual ao valor dela: em um `Enum` chamado `Cor`, a opção seria `Cor.AZUL`, e o valor, `Cor.AZUL.value`. Compare opção com opção.

Com textos soltos, um erro de digitação é um valor válido: a comparação dá `False`, e ninguém percebe. Com um `Enum`, um nome errado não existe, e o Python avisa na hora, com `AttributeError`.

    from enum import Enum

    class Naipe(Enum):
        OUROS = "o"
        COPAS = "c"

    Naipe("c") is Naipe.COPAS         # True
    Naipe.COPAS == "c"                # False
    [naipe.name for naipe in Naipe]   # ['OUROS', 'COPAS']

Chamar o `Enum` com um valor faz o caminho de volta, útil para o que vem de um arquivo ou do teclado. E dá para percorrer todas as opções.

O tipo também documenta: quem lê a classe sabe todas as possibilidades.

Onde se erra: misturar a opção com o valor dela. Converta na entrada e, dali em diante, use só as opções.
