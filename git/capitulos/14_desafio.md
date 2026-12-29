# Desafio

Uma tarefa de verdade usa vários comandos em seguida. O que falta não é nenhum deles, e sim o jeito de juntá-los.

## +100 Que comando usar

Quando algo dá errado, a primeira pergunta é sempre a mesma: alguém mais já tem esse commit?

[desenho enviado] O que é só seu pode ser refeito. O que os outros já têm só pode ser desfeito com um commit novo.

Estas são as situações de quase todo dia, com o comando de cada uma e a seção que o explica:

| O que você quer | Comando | Seção |
| Ver em que situação está | `git status` | 3 |
| Ver o que mudou e o que vai ser guardado | `git diff` e `git diff --staged` | 23 |
| Guardar só uma parte de um arquivo | `git add -p` | 16 |
| Tirar algo do preparo | `git restore --staged arquivo` | 12 |
| Jogar fora o que escreveu | `git restore arquivo` | 29 |
| Consertar o último commit | `git commit --amend` | 31 |
| Desfazer o último commit, sem perder nada | `git reset --soft HEAD~1` | 33 |
| Desfazer um commit que já foi enviado | `git revert código` | 36 |
| Guardar o trabalho para depois | `git stash -u` | 59 |
| Desistir de um merge no meio | `git merge --abort` | 51 |
| Trazer as novidades antes de começar | `git pull` | 70 |
| Enviar um branch novo | `git push -u origin nome` | 73 |
| Arrumar os commits antes de enviar | `git rebase -i HEAD~3` | 82 |
| Achar um commit que sumiu | `git reflog` | 90 |
| Achar o commit que quebrou tudo | `git bisect` | 94 |

Onde se erra: copiar da internet um comando com `--hard` ou `--force` sem saber o que ele joga fora. Antes dele, um `git status` e um `git branch antes` custam cinco segundos.

## 100 Olhar, agir, olhar

Quem usa bem o git não decorou mais comandos. Tem o hábito de olhar antes e depois de cada passo. O desenho da história responde quase tudo:

    git log --graph --all --format="%s%d"
    # * C (HEAD -> main)
    # | * B (tema)
    # |/
    # * A

Antes de uma operação que refaz commits, ponha um nome onde você está. Se algo der errado, há um lugar certo para voltar:

    git branch antes
    git rebase -q tema
    git reset -q --hard antes
    git log -1 --format=%s      # C

Em uma tarefa longa, vá por partes. Arrume cada branch antes de juntar. Junte um de cada vez, e primeiro o que não tem conflito. Marque a versão só quando o `main` estiver pronto. O envio é sempre o último, porque até ali tudo pode ser refeito.

[desenho plano] Uma tarefa longa, por partes. O envio vem no fim.

Onde se erra: tentar consertar um engano com pressa, com um comando atrás do outro. Pare e rode `git status`. Ele quase sempre diz em que situação você está e quais são as saídas.
