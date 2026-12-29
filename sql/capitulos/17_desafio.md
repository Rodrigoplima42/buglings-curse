# Juntando tudo

Uma consulta grande é feita das mesmas peças dos capítulos anteriores. O que muda é a ordem em que você as monta.

## 100 Montando uma consulta grande

Ninguém escreve uma consulta grande de uma vez. Ela é feita em etapas, e cada etapa é conferida antes da próxima.

Comece decidindo o que é uma linha do resultado: um mês, um cliente, uma loja. Isso define o `GROUP BY`. Depois monte o `FROM` e os `JOIN`, e olhe as linhas ainda sem agrupar. Só então agregue.

[desenho montar] Uma pergunta de cada vez, e uma olhada no resultado a cada passo.

O relatório daqui tem uma linha por dia, com o número de notas, o total e a diferença para o dia anterior. Primeiro, só a junção:

[tabela notas]
numero | dia
1 | 1
2 | 1
3 | 2

[tabela linhas]
nota | valor
1 | 10
1 | 20
2 | 5
3 | 50

    SELECT dia, numero, valor FROM notas JOIN linhas ON nota = numero;
    -- 1 | 1 | 10
    -- 1 | 1 | 20
    -- 1 | 2 | 5
    -- 2 | 3 | 50

A nota 1 tem duas linhas, e por isso aparece duas vezes. Sempre que uma tabela tem vários pares, as linhas da outra se repetem. É bom ver isso antes de contar:

    SELECT dia, COUNT(*), COUNT(DISTINCT numero), SUM(valor)
    FROM notas JOIN linhas ON nota = numero GROUP BY dia;
    -- 1 | 3 | 2 | 35
    -- 2 | 1 | 1 | 50

O `COUNT(*)` contou linhas da junção, e não notas. Quem conta notas é o `COUNT(DISTINCT numero)`.

O que depende do total pronto, como a comparação com o dia anterior, fica para uma etapa seguinte, com `WITH`:

    WITH por_dia AS (
        SELECT dia, COUNT(DISTINCT numero) AS notas,
            SUM(valor) AS total
        FROM notas JOIN linhas ON nota = numero
        GROUP BY dia
    )
    SELECT dia, notas, total,
        total - LAG(total) OVER (ORDER BY dia) AS diferenca
    FROM por_dia ORDER BY dia;
    -- 1 | 2 | 35 | NULL
    -- 2 | 1 | 50 | 15

[desenho pecas] As peças do relatório, com a seção de cada uma.

Onde se erra: confiar em um relatório só porque ele rodou. Escolha um grupo pequeno, faça a conta à mão e compare. Uma consulta errada não avisa: ela devolve números bonitos.
