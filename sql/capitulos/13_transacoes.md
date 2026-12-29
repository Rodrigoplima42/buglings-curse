# Transações

Vários comandos que valem como um só. Ou todos ficam, ou é como se nenhum tivesse acontecido.

## 84 Tudo ou nada

Transferir dinheiro são dois `UPDATE`: tirar de uma conta e pôr na outra. Se a luz acabar entre os dois, o dinheiro some. A *transação* faz com que os dois valham como um passo só.

[tabela contas]
nome | saldo
Lia | 100
Rui | 0

    BEGIN;
    UPDATE contas SET saldo = saldo - 60 WHERE nome = 'Lia';
    UPDATE contas SET saldo = saldo + 60 WHERE nome = 'Rui';
    SELECT saldo FROM contas;
    -- 40
    -- 60
    ROLLBACK;
    SELECT saldo FROM contas;
    -- 100
    -- 0

[desenho rascunho] Até o `COMMIT`, tudo é rascunho. Dá para passar a limpo ou jogar fora.

O `BEGIN` abre a transação, e há dois jeitos de fechá-la: o `COMMIT` confirma tudo, e o `ROLLBACK` desfaz tudo.

Lá dentro, você já vê as mudanças. Os outros programas só as veem depois do `COMMIT`. Se tudo cair antes dele, o banco volta sozinho ao que era.

Fora de uma transação, cada comando é confirmado na hora em que termina, e não há como voltar.

Onde se erra: abrir uma transação e esquecer de fechá-la. Enquanto ela tiver mudanças pendentes, nenhum outro programa consegue gravar no SQLite.

## 85 Um ponto para voltar

Às vezes, só um pedaço da transação deu errado. O `SAVEPOINT` marca um lugar no meio, como quem salva um jogo antes de uma parte difícil.

[tabela lista]
item
pão

    BEGIN;
    INSERT INTO lista VALUES ('leite');
    SAVEPOINT meio;
    INSERT INTO lista VALUES ('bolo');
    ROLLBACK TO meio;
    INSERT INTO lista VALUES ('café');
    COMMIT;
    SELECT * FROM lista;
    -- pão
    -- leite
    -- café

[desenho ponto_de_volta] A volta apaga o que veio depois da marca, e só isso.

O bolo foi desfeito, e o leite ficou. Depois da volta, a transação continua aberta. Já sem o `TO`, o `ROLLBACK` desfaz tudo e encerra a transação, e um `COMMIT` depois disso não tem o que confirmar:

    BEGIN; ROLLBACK;
    COMMIT;   -- erro: cannot commit - no transaction is active

Onde se erra: achar que voltar ao ponto o apaga. Ele continua marcado, e dá para voltar a ele de novo. Quem o retira é o `RELEASE`.
