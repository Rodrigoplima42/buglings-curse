# Juntando tudo

O último exercício do curso junta structs, classes, vectors, exceções e optional em um programa só. Aqui está o jeito de pensar que ajuda a chegar até o fim.

## 100 Juntando as peças

Um programa maior não tem ideias novas. Ele tem as mesmas, uma apoiada na outra. O `struct` cuida de um item e das contas dele. A classe cuida do conjunto e das regras para entrar nele.

Três ideias ajudam:

- *Cada conta mora com seus dados.* A classe pede o resultado ao item, em vez de refazer a conta.
- *Confira na entrada.* Se nada inválido entra na lista, os outros métodos não precisam se preocupar com isso. E, com a lista `private`, não há outra entrada.
- *Resolva um pedaço por vez.* Faça o primeiro método funcionar antes de olhar o seguinte.

[desenho estante] Tudo passa pelos métodos. A lista de aulas é assunto só da semana.

Veja uma semana de aulas, com as três ideias:

    struct Aula {
        std::string nome;
        int minutos = 0;

        double horas() const { return minutos / 60.0; }
    };

    class Semana {
    public:
        void marcar(const Aula& aula) {
            if (aula.minutos <= 0) {
                throw std::invalid_argument("aula sem duração");
            }
            aulas.push_back(aula);
        }

        double total() const {
            double soma = 0;
            for (const Aula& aula : aulas) {
                soma += aula.horas();
            }
            return soma;
        }

        std::optional<Aula> buscar(const std::string& nome) const {
            for (const Aula& aula : aulas) {
                if (aula.nome == nome) return aula;
            }
            return std::nullopt;
        }

    private:
        std::vector<Aula> aulas;
    };

    Semana semana;
    semana.marcar({"Dança", 90});
    semana.marcar({"Inglês", 30});
    semana.total()                       // 2
    semana.buscar("Dança")->minutos      // 90
    semana.buscar("Yoga").has_value()    // false
    semana.marcar({"Yoga", 0});          // std::invalid_argument

Repare no que não está aí. Não há `new`, nem `delete`, nem um destrutor. O vector devolve a memória dele, cada texto devolve a sua, e a semana some inteira na chave que fecha.

Depois daqui, o melhor exercício é um programa seu. O site cppreference.com tem a biblioteca inteira, e ler e gravar arquivos, com `<fstream>`, é um bom próximo assunto.

Onde se erra: escrever tudo e só então compilar. Vinte erros de uma vez assustam. Faça um pedaço pequeno funcionar, e depois o próximo.
