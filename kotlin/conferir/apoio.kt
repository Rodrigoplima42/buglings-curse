// Roda os blocos já compilados e anota o que cada comando mostrou, valeu ou lançou. Quem o chama é o conferir.py desta pasta.
package conferencia

import java.io.ByteArrayOutputStream
import java.io.File
import java.io.PrintStream

private val tela = ByteArrayOutputStream()
private val fichas = StringBuilder()
private var bloco = ""
var agora = -1

fun mostra(v: Any?): String = when (v) {
    null -> "null"
    is String -> "\"" + v.replace("\\", "\\\\").replace("\n", "\\n").replace("\t", "\\t").replace("\"", "\\\"") + "\""
    is Char -> "'$v'"
    is IntArray -> v.contentToString()
    is Array<*> -> v.contentToString()
    else -> v.toString()
}

private fun texto(s: String) = "\"" + s.map { if (it == '"' || it == '\\' || it < ' ') "\\u%04x".format(it.code) else it.toString() }.joinToString("") + "\""

private fun ficha(id: Int, valor: String?, erro: Throwable?) {
    val saida = tela.toString(Charsets.UTF_8)
    tela.reset()
    if (fichas.isNotEmpty()) fichas.append(",\n")
    val tipos = generateSequence<Class<*>>(erro?.javaClass) { it.superclass }.map { texto(it.simpleName) }.joinToString(",", "[", "]")
    fichas.append("{\"bloco\":${texto(bloco)},\"id\":$id,\"saida\":${texto(saida)},\"valor\":${valor?.let(::texto) ?: "null"},\"erro\":$tipos,\"mensagem\":${texto(erro?.message ?: "")}}")
}

fun comeca(id: Int) {
    agora = id
}

fun fim(id: Int) = ficha(id, null, null)

fun fim(id: Int, valor: Any?) = ficha(id, mostra(valor), null)

fun errou(id: Int, erro: Throwable) = ficha(id, null, erro)

fun main(args: Array<String>) {
    val saida = PrintStream(tela, true, Charsets.UTF_8)
    val original = System.out
    System.setOut(saida)
    System.setErr(PrintStream(ByteArrayOutputStream()))
    for (nome in File(args[0]).readLines()) {
        bloco = nome
        tela.reset()
        System.setIn("Ana\n20\n".byteInputStream())
        try {
            Class.forName("$nome.BlocoKt").getMethod("rodar__").invoke(null)
        } catch (e: java.lang.reflect.InvocationTargetException) {
            errou(agora, e.targetException)
        }
    }
    File(args[1]).writeText("[$fichas]")
    original.flush()
    Runtime.getRuntime().halt(0)
}
