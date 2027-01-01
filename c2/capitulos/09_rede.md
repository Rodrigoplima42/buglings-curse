# Rede

Uma conexão é mais um descritor: lê-se e escreve-se nela como em um arquivo. As novidades são a ordem dos bytes, os passos para ligar duas pontas e o combinado sobre onde cada mensagem acaba.

## 65 A ordem dos bytes

Há dois jeitos de guardar um número de vários bytes. Com o menos importante primeiro, é *little-endian*, o de Intel, AMD e quase todo ARM. Com o mais importante primeiro, é *big-endian*, o combinado da internet.

    uint16_t n = 0x1234;
    const unsigned char *b = (const unsigned char *)&n;
    b[0] == 0x34   // 1
    uint16_t r = htons(n);
    b = (const unsigned char *)&r;
    b[0] == 0x12   // 1

[desenho ordem_dos_bytes] O mesmo número, nas duas ordens. Sem converter, a porta 80 vira a 20480.

São quatro funções. O `h` é de *host*, este computador, e o `n`, de *network*, a rede:

| Função | Para onde | Bits |
| `htons` e `htonl` | daqui para a rede | 16 e 32 |
| `ntohs` e `ntohl` | da rede para cá | 16 e 32 |

Em um computador big-endian elas não fazem nada, e o mesmo código serve para os dois.

O endereço IP também vai na ordem da rede. A `inet_pton` já entrega convertido:

    struct in_addr ip;
    inet_pton(AF_INET, "10.0.0.7", &ip);
    ntohl(ip.s_addr) & 255   // 7

Texto não tem esse problema: em UTF-8, a ordem dos bytes de cada letra é fixa.

Onde se erra: esquecer dos dois lados. Se cliente e servidor esquecem juntos, tudo parece funcionar, na porta errada.

## 66 O telefone da recepção

Um servidor usa dois tipos de *socket*: um que só recebe as ligações, e outro, novo, para conversar com cada cliente. É a `accept` que entrega o segundo.

[desenho servidor] O da recepção nunca conversa. Cada cliente ganha um só para ele.

| Passo | O que faz |
| `socket` | cria o descritor |
| `bind` | escolhe o endereço e a porta |
| `listen` | avisa que vai receber ligações |
| `accept` | espera um cliente e devolve um descritor só para ele |
| `read` e `write` | conversa |
| `close` | desliga |

Do lado do cliente são só `socket`, `connect` e a conversa.

A porta 0 pede ao sistema uma que esteja livre, e a `getsockname` diz qual foi:

    int s = socket(AF_INET, SOCK_STREAM, 0);
    struct sockaddr_in e = {.sin_family = AF_INET};
    socklen_t n = sizeof e;
    bind(s, (struct sockaddr *)&e, sizeof e);
    getsockname(s, (struct sockaddr *)&e, &n);
    ntohs(e.sin_port) > 1023   // 1
    close(s);

O `INADDR_LOOPBACK`, o 127.0.0.1, é o próprio computador: ninguém de fora alcança. Para aceitar todos, usa-se `INADDR_ANY`.

Um servidor de verdade fica em um laço de `accept`. Para vários clientes, uma thread por cliente é o mais simples. Os que atendem milhares usam poucas threads e o `epoll`, que avisa quais conexões têm algo para ler.

Onde se erra: reiniciar o servidor e receber `Address already in use`. A porta fica presa por um minuto. A opção `SO_REUSEADDR`, antes do `bind`, resolve.

## 67 Onde acaba cada mensagem

Uma conexão TCP é um fluxo de bytes, sem divisão entre as mensagens. Dois `write` podem chegar em um `read` só, e um `write` pode chegar em vários. O TCP garante a ordem e que nada se perca no meio, e mais nada.

[desenho fluxo] Na rede, as mensagens viram uma fila só. Quem separa é o programa.

Há dois jeitos de separar:

- mandar o tamanho antes: é simples e serve para qualquer dado
- usar um separador, como o fim de linha: é legível, mas o texto não pode conter o separador

O protocolo da web usa os dois: linhas no cabeçalho, e um tamanho para o corpo. Separar por linhas é procurar o `'\n'` no que já chegou:

    const char *chegou = "GET /\nHost: a\n";
    const char *fim = strchr(chegou, '\n');
    fim - chegou   // 5

Um programa completo junta aqui o laço da seção 56: mesmo pedindo 7 bytes, a `read` pode trazer 3.

Um byte só permite tamanhos de até 255. Com 4 bytes, na ordem da rede, vai-se até 4 GB. Mas confira o número antes de pedir memória com ele: quem está do outro lado pode mandar o que quiser.

Onde se erra: testar no próprio computador, em que cada `write` costuma chegar inteiro. O defeito só aparece longe.

## 68 A web é texto

Para pedir uma página, o navegador abre uma conexão TCP e escreve algumas linhas de texto. A resposta tem uma linha de estado, os cabeçalhos, uma linha vazia e o corpo.

[desenho http] A linha vazia é o que separa o cabeçalho da página. Cada linha acaba com `\r\n`.

Juntando isto com o servidor da seção 66, você tem um servidor web. Troque o corpo por um arquivo lido do disco, e qualquer navegador mostra a página em `http://127.0.0.1:porta/`.

Para tirar o caminho da primeira linha, serve a `sscanf`, com limite de tamanho:

    char metodo[8], caminho[64];
    sscanf("GET /fotos HTTP/1.1", "%7s %63s", metodo, caminho)   // 2
    metodo    // "GET"
    caminho   // "/fotos"

O 7 e o 63 impedem um pedido enorme de escrever fora do array. O primeiro verme da internet, em 1988, se espalhou por uma falha desse tipo.

O `Content-Length` conta bytes, e não letras:

    strlen("Olá")   // 4

Nos sites com `https`, tudo isto passa por dentro de uma conexão cifrada. As versões novas do protocolo, HTTP/2 e HTTP/3, levam as mesmas informações em formato binário.

Onde se erra: servir o caminho pedido sem conferir. Um pedido por `/../../etc/passwd` sairia da sua pasta.
