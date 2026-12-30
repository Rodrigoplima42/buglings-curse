# Listas e tabelas

Itens com e sem ordem, e dados em linhas e colunas.

## 8 Listas

A `ul` mostra bolinhas, e serve quando a ordem não importa. A `ol` mostra números, e serve para passos e classificações. Nas duas, cada item é um `li`:

    <ol>
      <li>Abra a torneira.</li>
      <li>Molhe as mãos.</li>
    </ol>

[pagina 330] Os números são do navegador. Se entrar um passo no meio, ele conta de novo.

[confere]
qq("ol > li").length === 2

Uma lista pode ficar dentro de um item de outra:

[nova]

    <ul>
      <li>Frutas
        <ul>
          <li>Caju</li>
          <li>Manga</li>
        </ul>
      </li>
      <li>Verduras</li>
    </ul>

[pagina 330] O `</li>` de "Frutas" só vem depois da lista de dentro.

[confere]
q("li > ul").children.length === 2

[desenho lista_dentro] A lista de dentro pertence ao item, e não à lista de fora.

Onde se erra: pôr a lista de dentro entre dois `li`. Dentro de `ul` e de `ol`, só pode haver `li`. E digitar os números na mão: a `ol` conta sozinha.

## 9 Tabelas

Uma tabela é feita de linhas (`tr`), e cada linha, de células. O `th` é uma célula de título, e o `td`, de dado:

    <table>
      <thead>
        <tr>
          <th scope="col">Cidade</th>
          <th scope="col">Chuva</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <th scope="row">Recife</th>
          <td>40 mm</td>
        </tr>
        <tr>
          <th scope="row">Natal</th>
          <td>12 mm</td>
        </tr>
      </tbody>
    </table>

[pagina 330] Sem nenhum CSS, a tabela não tem linhas, mas as colunas já se alinham.

[confere]
qq("tbody tr").length === 2
caixa("tbody td").left === caixa("tr:last-child td").left

O `thead` guarda as linhas de título, e o `tbody`, as de dados.

O `scope` diz se o `th` é o título da coluna (`col`) ou da linha (`row`). Com ele, o leitor de tela diz "Recife, Chuva, 40 mm" em vez de só "40 mm".

Onde se erra: deixar uma célula de fora quando não há dado. Não existe "célula da coluna 3": é a posição que conta, então a vazia também precisa estar lá. E tabela é para dados, não para montar a página em colunas, que é assunto do CSS.

## 10 Células que ocupam mais espaço

O `colspan` estica a célula para o lado, e o `rowspan`, para baixo. O número é quantas colunas, ou linhas, ela ocupa ao todo:

    <table>
      <tr><th colspan="3">Barco para a ilha</th></tr>
      <tr><td rowspan="2">Manhã</td><td>8h</td><td>ida</td></tr>
      <tr><td>9h</td><td>volta</td></tr>
    </table>

[usa]
td, th { border: 1px solid #6FAFD6; padding: 4px 14px; }
table { border-collapse: collapse; }

[pagina 330] A última linha tem só duas células: a primeira coluna já está ocupada por "Manhã". As bordas vieram de um CSS à parte.

[confere]
Math.abs(largura("th") - largura("table")) < 3
altura("[rowspan]") > 1.8 * altura("td + td")
qq("tr:last-child td").length === 2

[desenho rowspan] Quem estica toma o lugar de alguém.

Junte células só quando o dado é mesmo um só. Muitas junções deixam a tabela difícil de entender para quem a ouve.

Onde se erra: esticar uma célula e não tirar as que ficaram no lugar dela. Com `rowspan="2"`, a linha de baixo escreve uma célula a menos. Se escrever todas, a última sai para fora da tabela.
