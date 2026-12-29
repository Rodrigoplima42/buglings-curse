# Assíncrono

Quem espera uma resposta da internet não está calculando nada. Com `async` e `await`, o programa aproveita esse tempo em vez de ficar parado.

## 99 `async` e `await`

Algumas coisas demoram, como buscar dados na internet. Um método assim devolve uma `Task`, que é a promessa de um valor: `Task<int>` é a promessa de um `int`. O `await` espera a promessa se cumprir e entrega o valor, sem travar o resto do programa. Um método que usa `await` é declarado com `async`.

    async Task<int> Medir(int valor)
    {
        await Task.Delay(50);
        return valor;
    }

    await Medir(7)   // 7

O `Task.Delay` só espera, sem fazer nada: aqui, 50 milésimos de segundo. Ele faz o papel de uma resposta que demora.

Com `await`, o método é pausado naquele ponto e devolve o controle. Quando a resposta chega, ele continua de onde estava. Em um programa com janelas, é isso que evita que a tela congele.

A tarefa começa quando o método é chamado, e não no `await`. Isso permite iniciar várias e só então esperar:

    var a = Medir(1);
    var b = Medir(2);
    await a + await b   // 3

[desenho duas_esperas] Uma depois da outra, as esperas se somam. Iniciadas juntas, correm ao mesmo tempo.

As duas esperas acontecem ao mesmo tempo, e o total é de cerca de 50 milésimos, e não 100.

| Escrito assim | O que é |
| `Task<int>` | a promessa de um `int` |
| `Task` | a promessa de terminar, sem valor nenhum |
| `await tarefa` | espera e entrega o valor |
| `await Task.WhenAll(a, b)` | espera todas de uma vez |

Onde se erra: esquecer o `await` e ficar com a promessa no lugar do valor. Os tipos denunciam: `Task<int>` não é `int`. Se o resultado não interessa, o compilador só avisa, e o programa pode acabar antes da tarefa.

    int medida = Medir(7);   // não compila
