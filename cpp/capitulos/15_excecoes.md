# Exceções

Quando algo dá errado no meio do caminho, uma exceção avisa quem chamou. E, em C++, tudo o que estava aberto se fecha na subida.

## 96 `try` e `catch`

Uma exceção interrompe a função na hora e sobe por quem a chamou, até achar um `catch` que a aceite. Se ninguém a aceitar, o programa acaba.

    int lido = 0;
    try {
        lido = std::stoi("doze");
        lido = 99;
    } catch (const std::invalid_argument& erro) {
        lido = -2;
    }
    lido   // -2

[desenho excecao_sobe] A exceção sobe de chamada em chamada. No caminho, os destrutores rodam, e nada vaza.

O 99 nunca foi guardado. O bloco para no ponto em que deu errado e não volta.

Os tipos formam uma família. As exceções da biblioteca descendem de `std::exception`, e um `catch` da mãe aceita todas as filhas. Por isso, com vários `catch`, os mais específicos vêm primeiro. O método `what()` conta o motivo em texto.

    try {
        std::vector<int> v = {1, 2};
        std::cout << v.at(7);
    } catch (const std::invalid_argument& erro) {
        std::cout << "valor ruim";
    } catch (const std::exception& erro) {
        std::cout << "outro problema";
    }

    // outro problema

Onde se erra: um `catch` vazio, só para o programa não cair. O problema continua, e agora ninguém fica sabendo. Trate o que você sabe resolver e deixe o resto subir.

## 97 `throw`

Uma função que recebe um valor impossível tem poucas saídas: fingir que deu certo, devolver um código que ninguém confere, ou *lançar*. Uma exceção não é ignorada sem querer.

    double raiz(double x) {
        if (x < 0) {
            throw std::invalid_argument("raiz de número negativo");
        }
        return std::sqrt(x);
    }

    raiz(49)   // 7
    raiz(-1)   // std::invalid_argument

[desenho recusar_cedo] O valor ruim é barrado na entrada, antes de estragar alguma coisa lá dentro.

A conferência vem antes de tudo. Assim, quando a exceção sai, nada foi mudado pela metade.

O tipo ajuda a contar o problema:

| Tipo | Quando usar |
| `std::invalid_argument` | um valor que não serve |
| `std::out_of_range` | uma posição que não existe |
| `std::runtime_error` | algo de fora falhou, como um arquivo que sumiu |

Onde se erra: usar exceção para o que é normal. Não achar um item em uma busca não é um desastre, e um `optional` diz isso melhor. Lance quando a função não tem como cumprir o que prometeu.
