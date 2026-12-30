# Buscar dados

Pedir a outro computador, esperar sem travar e lidar com o não.

## 88 O primeiro pedido

O `fetch` pede um endereço e devolve uma *promessa*: algo que ainda vai chegar. O `await` espera por ela, dentro de uma função `async`:

[arquivo clima.json]
{ "cidade": "Olinda", "graus": 29 }

[separa]

    async function mostrarClima() {
      const resposta = await fetch("clima.json");
      const clima = await resposta.json();
      console.log(clima.graus);
    }

    mostrarClima();
    console.log("a página continua viva");

    // a página continua viva
    // 29

[desenho duas_esperas] São duas esperas: a resposta começa a chegar, e depois o conteúdo inteiro.

O `json()` lê o texto como JSON. Para o texto puro, `text()`.

Enquanto espera, os botões funcionam. O `await` para só a função em que está.

O arquivo `.json` é só dados: os nomes vão entre aspas duplas, e não há comentários nem vírgula depois do último item.

O `fetch` precisa que a página venha de um servidor. Aberta direto do disco, com `file://`, ele é recusado.

Onde se erra: esquecer um `await`. A variável fica com a promessa, e o que se lê dela é `undefined`:

[nova]

    async function semEsperar() {
      const resposta = fetch("clima.json");
      console.log(resposta.status);
    }
    await semEsperar();

    // undefined

No console, uma promessa aparece como `Promise`, e esse é o sinal.

## 89 A resposta também pode ser um não

Toda resposta tem um número, o *status*:

| Status | O que quer dizer
| 200 a 299 | deu certo
| 403 | não pode
| 404 | não existe
| 500 a 599 | o problema é do outro lado

O `fetch` só dá erro se a resposta não chegou, como sem internet. Um 404 é uma resposta como as outras, e quem confere é você:

    async function buscar(endereco) {
      const resposta = await fetch(endereco);
      if (!resposta.ok) {
        console.log(`Não deu: ${resposta.status}`);
        return;
      }
      console.log("Chegou");
    }

    await buscar("clima.json");
    await buscar("neve.json");

    // Chegou
    // Não deu: 404

[desenho tres_voltas] Três fins para um pedido. Só o último cai no `catch`.

O `ok` é `true` quando o status vai de 200 a 299. Sem conferir, o `json()` tenta ler a página de erro como se fossem os dados, e a mensagem fala de JSON, longe do motivo de verdade.

Para um endereço com algo que a pessoa escreveu, use `encodeURIComponent`, porque um espaço ou um `&` mudaria o endereço:

    encodeURIComponent("pão & café")   // "p%C3%A3o%20%26%20caf%C3%A9"

Onde se erra: tratar só o caso bom, porque no teste ele sempre dá certo. Troque o endereço por um que não existe e veja o que a sua página faz.

## 90 Os três estados de uma busca

Toda busca pode estar esperando, ter dado certo ou ter dado errado, e a página precisa mostrar os três:

    <button>Salvar</button>
    <p role="status"></p>

[separa]

    const botao = document.querySelector("button");
    const aviso = document.querySelector("p");

    async function aoClicar(salvar) {
      botao.disabled = true;
      aviso.textContent = "Salvando...";
      try {
        await salvar();
        aviso.textContent = "Salvo.";
      } catch {
        aviso.textContent = "Sem conexão. Tente de novo.";
      } finally {
        botao.disabled = false;
      }
    }

[usa]
if (innerWidth === 211) aoClicar(() => new Promise(() => {}));
if (innerWidth === 212) aoClicar(async () => {});
if (innerWidth === 213) aoClicar(async () => { throw new Error("sem rede"); });

[pagina 211 "esperando" | 212 "deu certo" | 213 "deu errado"] O botão só fica desligado durante a espera.

[confere]
q("button").disabled && q("p").textContent === "Salvando..."

[confere 2]
!q("button").disabled && q("p").textContent === "Salvo."

[confere 3]
!q("button").disabled && q("p").textContent.startsWith("Sem conexão")

O `await` dentro do `try` faz o erro da promessa cair no `catch`. Sem o `await`, ele escapa.

O `finally` roda nos dois casos. É o lugar de desfazer o que se fez no começo: ligar o botão, esconder a rodinha.

O `role="status"` faz o leitor de tela ler a mensagem quando ela muda, sem tirar a pessoa de onde está.

Diga o que a pessoa pode fazer. "Sem conexão. Tente de novo." ajuda mais que "Erro inesperado".

Onde se erra: ligar o botão de volta só no caminho bom. A pessoa vê a falha e não consegue tentar outra vez.

## 91 Quem chega por último

As respostas não chegam na ordem dos pedidos. Em uma busca que pede a cada letra, a resposta de "ca" pode chegar depois da de "casa", e ficar por cima.

[desenho corrida] O pedido mais velho chega depois, e apaga o certo.

Um jeito é numerar os pedidos, e só aceitar o mais novo:

    let vez = 0;

    async function buscar(texto, demora) {
      const minha = ++vez;
      await fetch(`eco?texto=${texto}&demora=${demora}`);
      if (minha !== vez) return;
      console.log(`mostra ${texto}`);
    }

    buscar("ca", 300);
    buscar("casa", 50);

    // mostra casa

Outro é cancelar o anterior, com o `AbortController`:

[nova]

    const controle = new AbortController();
    const pedido = fetch("eco?demora=300", { signal: controle.signal });
    controle.abort();

    try {
      await pedido;
    } catch (erro) {
      console.log(erro.name);
    }

    // AbortError

Onde se erra: testar com a internet rápida, em que tudo chega na ordem. As ferramentas do navegador têm uma opção para fingir uma conexão lenta. Esse defeito aparece às vezes, e por isso é dos mais difíceis de achar.

## 92 Mandar dados

O `fetch` também manda. O segundo argumento diz como:

    const resposta = await fetch("/recados", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ texto: "Oi!" }),
    });
    resposta.status   // 201

O método diz a intenção:

| Método | Para que serve
| `GET` | ler. É o que vale se você não disser nada
| `POST` | criar
| `PUT` | trocar
| `PATCH` | mudar uma parte
| `DELETE` | apagar

[desenho partes_do_pedido] O que vai no barquinho.

O `body` precisa ser um texto, um `FormData` ou um arquivo. Um objeto comum vira outra coisa:

    String({ texto: "Oi!" })   // "[object Object]"

Com um `FormData`, não ponha o `Content-Type`: o navegador o escreve.

Do outro lado, tem de haver um programa que receba. Um site só de arquivos não guarda nada.

Onde se erra: não pensar no clique duplo. Entre o clique e a resposta passa um tempo, e muita gente clica de novo. Desligue o botão durante a espera. Se o pedido for sério, como um pagamento, quem recebe também precisa reconhecer a repetição.
