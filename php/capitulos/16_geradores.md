# Geradores

Entregar os valores um por um, só quando alguém pede.

## 99 A função que faz pausa

Uma função comum entrega tudo no fim. Um *gerador* entrega aos poucos: dá um valor com o `yield`, para onde está, com todas as variáveis, e só continua quando alguém pede mais.

    function contar(): Generator
    {
        echo "[a]";
        yield 1;
        echo "[b]";
        yield 2;
    }

    foreach (contar() as $n) {
        echo $n;
    }

    // [a]1[b]2

[desenho gerador] A cada pedido, um valor. Entre um e outro, a função dorme.

Chamar a função não roda nada. Só o `foreach` a põe para andar.

O ganho é de memória. Ler um milhão de linhas para um array ocupa muito. Com um gerador, há uma linha por vez, e quem usa nem nota a diferença:

    function linhas(string $arquivo): Generator
    {
        $f = fopen($arquivo, "r");
        while (($linha = fgets($f)) !== false) {
            yield rtrim($linha);
        }
        fclose($f);
    }

    file_put_contents("lista.txt", "um\ndois\n");

    foreach (linhas("lista.txt") as $linha) {
        echo "$linha, ";
    }

    // um, dois,

Um gerador pode até não ter fim. Quem usa é que decide quando parar:

    function pares(): Generator
    {
        for ($n = 2; ; $n += 2) {
            yield $n;
        }
    }

    foreach (pares() as $n) {
        if ($n > 8) {
            break;
        }
        echo "$n ";
    }

    // 2 4 6 8

Para ter tudo em um array, use o `iterator_to_array`, desde que ele tenha fim:

    iterator_to_array(linhas("lista.txt"))   // ["um", "dois"]

Onde se erra: percorrer o mesmo gerador duas vezes. Ele anda só para a frente. Para recomeçar, chame a função de novo.
