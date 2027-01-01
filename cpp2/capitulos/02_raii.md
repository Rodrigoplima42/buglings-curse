# RAII

Quem pega precisa devolver. Em C++, essa obrigação fica com um objeto, e não com a sua memória: o construtor pega, o destrutor devolve, e nenhum caminho de saída escapa.

## 11 O recurso mora em um objeto

A ideia tem um nome feio, *RAII*, e é a mais importante do C++: quem pega o recurso é o construtor, e quem devolve é o destrutor. O tempo de vida do recurso vira o tempo de vida de uma variável.

    struct Porta {
        std::string nome;
        Porta(std::string n) : nome(n) { std::print("abre {}, ", nome); }
        ~Porta() { std::print("fecha {}, ", nome); }
    };

    {
        Porta a("A");
        Porta b("B");
    }
    std::println("fim");     // abre A, abre B, fecha B, fecha A, fim

[desenho abre_e_fecha] A ordem de saída é a inversa da de entrada, porque a segunda pode depender da primeira.

Um `return` no meio, um `break` ou uma exceção também saem do bloco, e o destrutor roda do mesmo jeito. Não há caminho esquecido.

Você já usa isso sem notar. O `vector` devolve a memória, o `ofstream` fecha o arquivo, o `unique_ptr` apaga o objeto. Nenhum deles pede que você lembre.

Linguagens com coletor de lixo cuidam da memória, mas não sabem quando fechar um arquivo, e por isso têm `finally`, `with` ou `defer`. Aqui o mesmo mecanismo serve para tudo.

Onde se erra: criar o objeto sem nome. Em `Porta("A");`, ele nasce e morre na mesma linha. Dê um nome para ele durar até o fim do bloco.

## 12 Um `unique_ptr` para qualquer recurso

O `unique_ptr` tem um segundo tipo, que quase nunca se escreve: o *liberador*. O padrão faz um `delete`. Trocando-o, ele passa a cuidar de qualquer coisa que tenha um "pegar" e um "devolver": arquivos do C, conexões, janelas, memória do `malloc`.

    struct Livre {
        void operator()(char* p) const { std::free(p); }
    };

    std::unique_ptr<char, Livre> copia(strdup("do C"));
    std::string(copia.get())                // "do C"

[desenho liberador] A corda é a mesma. O que muda é o que acontece quando ela solta.

Um tipo vazio como `Livre` não ocupa espaço nenhum. Dá também para passar uma função, mas aí ela vai guardada lá dentro, e o tamanho dobra:

    std::unique_ptr<char, void (*)(void*)> outra(strdup("x"), std::free);
    sizeof(copia) == sizeof(char*)          // true
    sizeof(outra) == 2 * sizeof(char*)      // true

O liberador só é chamado se o ponteiro não for nulo. Então um `fopen` que falhou, e devolveu `nullptr`, não causa problema.

Onde se erra: chamar `fclose(arquivo.get())` à mão. O `unique_ptr` não fica sabendo, e fecha de novo no fim. Para fechar antes da hora, use `arquivo.reset()`.

## 13 O `catch` que você não precisa escrever

Uma operação em três passos falha no terceiro, e é preciso desfazer os dois primeiros. O jeito comum seria um `try` por passo, um dentro do outro. Com uma *guarda* por passo, cada desfazer fica ao lado do que ele desfaz:

    struct Guarda {
        std::function<void()> acao;
        bool ativa = true;
        ~Guarda() { if (ativa) acao(); }
    };

    std::string registro;
    try {
        Guarda um{[&] { registro += "desfaz 1;"; }};
        Guarda dois{[&] { registro += "desfaz 2;"; }};
        throw std::runtime_error("falhou no passo 3");
    } catch (const std::exception&) {
    }
    registro                   // "desfaz 2;desfaz 1;"

[desenho desfazer] Na falha, cada guarda desfaz o seu passo, da última para a primeira.

Quando uma exceção passa por uma função, o C++ destrói as variáveis dela no caminho. É isso que faz o RAII valer também para falhas.

Se tudo der certo, a guarda precisa ser avisada, com `ativa = false` no fim. É a mesma ideia de uma transação em um banco de dados, que volta atrás se ninguém a confirmar.

Onde se erra: criar a guarda sem dar um nome. Ela some na mesma linha, e desfaz na hora.

## 14 Quando é que um objeto existe

Um objeto só passa a existir quando o construtor termina. Se ele lança antes, não há o que destruir, e o destrutor não é chamado. Os campos, porém, são objetos completos, e são destruídos na ordem inversa.

    struct Peca {
        std::string nome;
        ~Peca() { std::print("solta {}, ", nome); }
    };
    struct Robo {
        Peca braco{"braço"};
        Peca perna{"perna"};
        Robo() { throw std::runtime_error("sem pilha"); }
        ~Robo() { std::print("isto nunca aparece"); }
    };

    try {
        Robo r;
    } catch (const std::exception& e) {
        std::print("{}", e.what());
    }

    // solta perna, solta braço, sem pilha

[desenho nasceu_ou_nao] O robô não chegou a nascer. As peças dele, sim, e por isso são destruídas.

Daí uma regra prática: um recurso por classe. Cada campo cuida do seu, e a classe que junta vários não precisa de destrutor nenhum.

Com dois ponteiros crus no mesmo construtor, o problema aparece até sem um `throw` seu: se o segundo `new` falhar, o primeiro vaza.

Onde se erra: pôr um `try` dentro do construtor para fazer `delete` à mão. Funciona, mas precisa ser refeito a cada campo novo.

## 15 Duas exceções ao mesmo tempo

Os destrutores também rodam enquanto uma exceção está voando. Se um deles lançasse outra, haveria duas ao mesmo tempo, e o C++ não teria como escolher. Por isso todo destrutor é `noexcept`, a não ser que você diga o contrário, e uma exceção que sai dele derruba o programa:

    struct Teimoso {
        ~Teimoso() { std::vector<int>().at(0); }
    };

    { Teimoso t; }     // cai

Mas então quem usa nunca fica sabendo do erro? O costume é oferecer os dois caminhos: um método que pode falhar, para quem se importa, e o destrutor como rede de segurança.

    struct Arquivo {
        bool aberto = true;
        void fechar() {
            aberto = false;
            throw std::runtime_error("não gravou");
        }
        ~Arquivo() {
            if (aberto) try { fechar(); } catch (...) {}
        }
    };

    Arquivo a;
    a.fechar();                // std::runtime_error

[desenho dois_caminhos] Quem quer saber chama `fechar()`. Quem esquece ainda tem a rede.

É assim que funciona o `std::ofstream`: o destrutor fecha calado, e quem quer saber se deu certo chama `close()` e confere. O `catch (...)` pega qualquer exceção, de qualquer tipo.

Onde se erra: engolir o erro sem deixar rastro. Anote em algum lugar, nem que seja um contador.

## 16 As garantias de quem pode falhar

O C++ classifica uma função pelo que acontece se ela lançar:

| Garantia | Se falhar |
| nenhuma | o objeto pode ficar estragado |
| básica | nada vaza, e o objeto continua usável, mas pode ter mudado |
| forte | é como se nada tivesse acontecido |
| `noexcept` | não falha |

O truque de *copiar e trocar* dá a garantia forte quase de graça. Tudo o que pode falhar acontece em uma cópia. No fim, uma troca de ponteiros, que não falha:

    struct Lista {
        std::vector<int> itens;
        void acrescentar(const std::vector<int>& novos) {
            auto copia = itens;
            for (int n : novos) {
                if (n < 0) throw std::invalid_argument("negativo");
                copia.push_back(n);
            }
            std::swap(itens, copia);
        }
    };

    Lista l{{1}};
    l.acrescentar({2, 3, -1});     // std::invalid_argument
    l.itens                        // {1}
    l.acrescentar({2, 3});
    l.itens                        // {1, 2, 3}

[desenho copiar_e_trocar] O trabalho arriscado é feito no rascunho. Só a troca toca no original.

Em um `operator=`, ele também resolve o objeto atribuído a si mesmo, sem nenhum `if`, e o conteúdo velho vai embora com a cópia. O preço é fazer uma cópia inteira mesmo quando a memória atual serviria.

Onde se erra: misturar o que pode falhar com o que já altera o objeto. Separe em dois tempos: primeiro preparar, depois trocar.
