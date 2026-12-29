# Juntando tudo

Ler dados de fora, transformá-los em tipos seus e só então fazer as contas.

## 100 Um programa inteiro

Este desenho aparece em muitos programas. Ele tem três partes, e cada uma só confia na anterior.

A primeira diz quais são as possibilidades:

    sealed interface Registro { val dia: Int }
    data class Pesca(override val dia: Int, val quilos: Int) : Registro
    data class Chuva(override val dia: Int) : Registro

A segunda é a fronteira. É ali que se desconfia de tudo o que vem de fora. O que não presta vira `null`:

    fun ler(linha: String): Registro? {
        val partes = linha.split(";").map { it.trim() }
        val dia = partes[0].toIntOrNull() ?: return null
        return when (partes.getOrNull(1)) {
            "chuva" -> Chuva(dia)
            "pesca" -> partes.getOrNull(2)
                ?.toIntOrNull()
                ?.let { Pesca(dia, it) }
            else -> null
        }
    }

    ler("3; pesca; 12")   // Pesca(dia=3, quilos=12)
    ler("4; chuva")       // Chuva(dia=4)
    ler("x; pesca; 9")    // null

[desenho programa] O texto entra de qualquer jeito. Da fronteira para dentro, só passa o que é válido.

Na terceira, todo valor já é bom, e o código fica simples. O `mapNotNull` lê cada linha e joga fora os `null`:

    val caderno = """
        1; pesca; 12
        2; chuva
        3; pesca; muito
        4; pesca; 30
    """.trimIndent()

    val registros = caderno.lines().mapNotNull { ler(it) }
    registros.size   // 3

    registros.filterIsInstance<Pesca>().sumOf { it.quilos }   // 42

O `when` cobra uma resposta para cada tipo. Se um dia existir um `Vento`, o compilador mostra o que falta mudar:

    fun contar(r: Registro) = when (r) {
        is Pesca -> "dia ${r.dia}: ${r.quilos} kg"
        is Chuva -> "dia ${r.dia}: ninguém saiu"
    }

    contar(registros[1])   // "dia 2: ninguém saiu"

Vá em partes. Escreva a primeira função, rode, e só então passe para a próxima. Se travar, mostre os valores na tela com `println`, e apague depois.

Onde se erra: conferir os dados em todo lugar. Se a fronteira deixou passar, o resto do programa pode confiar.
