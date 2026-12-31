// Compila e roda os exemplos da apostila de Java, e compara com o resultado escrito depois do //.
//
// Uso: python3 conferir.py java
//      python3 conferir.py java 05 06      só estes capítulos
//      python3 conferir.py java --erros    mostra também as mensagens do compilador
//
// Confere, dentro de cada seção:
//     9 / 4                       // 2                       quanto vale a expressão, sem ponto e vírgula
//     IO.println("oi");           // oi                      o que foi mostrado na tela
//     Integer.parseInt("oi")      // NumberFormatException   a exceção
//     int dia = "dez";            // não compila             o compilador precisa mesmo recusar
//     List crua = textos;         // o javac avisa           o compilador precisa avisar, e só nas linhas marcadas
// e também a saída inteira, quando ela vem em comentários depois do código. Os comentários que não são
// resultado aparecem no fim, para ninguém achar que foram conferidos.

import java.lang.reflect.InvocationTargetException;
import javax.tools.*;

// Entra em cada programa. O que ele anota é lido depois que o programa acaba.
final String ANOTADOR = """
        import java.io.*;
        import java.util.*;

        class __A {
            static final List<String> problemas = new ArrayList<>();
            static final ByteArrayOutputStream tela = new ByteArrayOutputStream();
            static int certos, inicio;

            static void valor(String codigo, Object valor, String esperado) {
                comparar(codigo, mostrar(valor), esperado);
            }

            static void antes() {
                inicio = texto().length();
            }

            static void saida(String codigo, String esperado) {
                comparar(codigo, texto().substring(inicio).strip(), esperado);
            }

            static void contem(String codigo, String esperado) {
                comparar(codigo, texto().lines().toList().contains(esperado) ? esperado : texto(), esperado);
            }

            static void erro(String codigo, Throwable e, String esperado) {
                comparar(codigo, e.getClass().getSimpleName(), esperado);
            }

            static void tudo(String esperado) {
                comparar("a saída do bloco", String.join("\\n", texto().lines().map(String::stripTrailing).toList()), esperado);
                tela.reset();
            }

            static String texto() {
                System.out.flush();
                return tela.toString();
            }

            static void comparar(String codigo, String obtido, String esperado) {
                certos++;
                if (!obtido.equals(esperado)) {
                    problemas.add(codigo + "\\n      escrito: " + esperado + "\\n      obtido:  " + obtido);
                }
            }

            static String mostrar(Object v) {
                return switch (v) {
                    case null -> "null";
                    case String s -> '"' + s.replace("\\n", "\\\\n") + '"';
                    case Character c -> "'" + c + "'";
                    default -> v.toString();
                };
            }
        }
        """;

final Pattern NOTA = Pattern.compile("(?s)^(.*\\S) {2,}// ([^\\n]*)$");
final Pattern EXCECAO = Pattern.compile("\\w+(Exception|Error)");
final Pattern TIPO = Pattern.compile("(?s)^(@\\w+(\\([^)]*\\))?\\s+)*((public|static|final|abstract|sealed|non-sealed)\\s+)*(class|record|enum|@?interface)\\s.*");
final Pattern METODO = Pattern.compile("(?s)^((public|static|final)\\s+)*(<[^(]*>\\s+)?(?!return|new|else|throw)[\\w<>\\[\\], ?]+\\s+\\w+\\([^)]*\\)\\s*(throws\\s+[\\w, ]+)?\\{.*\\}$");
final Pattern COMANDO = Pattern.compile("(?s)^(if|for|while|do|try|switch|\\{).*\\}$");
final Pattern CHAMADA = Pattern.compile("(?s)^[\\w.]+\\(.*\\);$");

final JavaCompiler compilador = ToolProvider.getSystemJavaCompiler();

// Abrir as classes do Java é o mais demorado de cada compilação: cada linha de execução abre uma vez só.
final ThreadLocal<JavaFileManager> biblioteca = ThreadLocal.withInitial(() -> compilador.getStandardFileManager(null, null, null));
// As seções são conferidas ao mesmo tempo, e cada uma escreve na sua tela.
final ThreadLocal<OutputStream> tela = new ThreadLocal<>();

class Resultado {
    final StringBuilder saida = new StringBuilder();
    final List<String> soltos = new ArrayList<>();
    int certos;
    int recusas;
    int ruins;

    void problema(String secao, String texto) {
        ruins++;
        saida.append("seção ").append(secao).append(": ").append(texto).append("\n\n");
    }
}

record Secao(String numero, List<String> blocos) {}

record Recusada(int bloco, int linha) {}

record Traducao(StringBuilder imports, StringBuilder membros, StringBuilder comandos, List<Integer> recusadas, List<String> avisos, List<String> soltos) {}

record Programa(Map<String, byte[]> classes, List<Diagnostic<? extends JavaFileObject>> erros, String codigo) {}

void main(String[] args) throws Exception {
    Locale.setDefault(Locale.of("pt", "BR"));
    boolean verErros = List.of(args).contains("--erros");
    var capitulos = Arrays.stream(args).skip(1).filter(a -> a.matches("\\d+")).toList();
    var arquivos = new ArrayList<Path>();
    try (var pasta = Files.newDirectoryStream(Path.of(args[0]), "*.md")) {
        for (Path arquivo : pasta) {
            if (capitulos.isEmpty() || capitulos.contains(arquivo.getFileName().toString().split("_")[0])) {
                arquivos.add(arquivo);
            }
        }
    }
    Collections.sort(arquivos);

    // Os exemplos que leem do teclado recebem sempre 20.
    System.setIn(new ByteArrayInputStream("20\n".repeat(100).getBytes()));
    PrintStream telaReal = System.out;
    System.setOut(new PrintStream(new OutputStream() {
        @Override
        public void write(int b) throws IOException {
            tela.get().write(b);
        }

        @Override
        public void write(byte[] b, int inicio, int quantos) throws IOException {
            tela.get().write(b, inicio, quantos);
        }
    }, true));
    int blocos = 0;
    int certos = 0;
    int recusas = 0;
    int ruins = 0;
    var soltos = new ArrayList<String>();
    try (var grupo = Executors.newFixedThreadPool(Math.clamp(Runtime.getRuntime().availableProcessors() / 2, 1, 4))) {
        var tarefas = new LinkedHashMap<String, Future<Resultado>>();
        for (Path arquivo : arquivos) {
            for (Secao secao : secoes(arquivo)) {
                blocos += secao.blocos.size();
                tarefas.put(secao.numero, grupo.submit(() -> conferirSecao(secao, verErros)));
            }
        }
        for (var tarefa : tarefas.entrySet()) {
            Resultado r;
            try {
                r = tarefa.getValue().get(15, TimeUnit.SECONDS);
            } catch (TimeoutException e) {
                telaReal.println("seção " + tarefa.getKey() + ": um exemplo não termina. A conferência parou aqui.");
                System.exit(1);
                return;
            }
            telaReal.print(r.saida);
            soltos.addAll(r.soltos);
            certos += r.certos;
            recusas += r.recusas;
            ruins += r.ruins;
        }
    }
    soltos.forEach(telaReal::println);
    telaReal.println("%d blocos de código, %d resultados conferidos, %d linhas que não compilam, %d problemas".formatted(blocos, certos, recusas, ruins));
    System.exit(ruins > 0 ? 1 : 0);
}

Resultado conferirSecao(Secao secao, boolean verErros) throws Exception {
    var r = new Resultado();
    // Os blocos de uma seção dividem os nomes. Quando um repete um nome, começa ali um programa novo.
    var grupo = new ArrayList<String>();
    for (String bloco : secao.blocos) {
        var tentativa = new ArrayList<>(grupo);
        tentativa.add(bloco);
        if (!grupo.isEmpty() && compilar(tentativa, null).erros.stream().anyMatch(d -> d.getCode().contains("already.defined"))) {
            conferir(secao.numero, grupo, r, verErros);
            grupo.clear();
        }
        grupo.add(bloco);
    }
    if (!grupo.isEmpty()) {
        conferir(secao.numero, grupo, r, verErros);
    }
    return r;
}

void conferir(String secao, List<String> grupo, Resultado r, boolean verErros) throws Exception {
    Programa programa = compilar(grupo, null);
    String[] linhas = programa.codigo.split("\n");
    var avisos = new ArrayList<String>();
    grupo.forEach(bloco -> avisos.addAll(traduzir(bloco, -1).avisos));
    for (var d : programa.erros) {
        if (d.getKind() != Diagnostic.Kind.ERROR && d.getLineNumber() > 0 && avisos.contains(linhas[(int) d.getLineNumber() - 1].strip())) {
            continue;
        }
        r.problema(secao, d.getMessage(null) + "\n      " + (d.getLineNumber() > 0 ? linhas[(int) d.getLineNumber() - 1].strip() : ""));
    }
    for (String aviso : avisos) {
        r.certos++;
        if (programa.erros.stream().noneMatch(d -> d.getLineNumber() > 0 && linhas[(int) d.getLineNumber() - 1].strip().equals(aviso))) {
            r.problema(secao, "o javac não avisa, mas o texto diz que sim: " + aviso);
        }
    }
    for (String bloco : grupo) {
        traduzir(bloco, -1).soltos.forEach(s -> r.soltos.add("seção " + secao + ": comentário comum, não conferido: " + s));
    }
    if (programa.classes.isEmpty()) {
        return;
    }

    var classes = new ClassLoader() {
        @Override
        protected Class<?> findClass(String nome) throws ClassNotFoundException {
            byte[] b = programa.classes.get(nome);
            if (b == null) {
                throw new ClassNotFoundException(nome);
            }
            return defineClass(nome, b, 0, b.length);
        }
    };
    var anotador = classes.loadClass("__A");
    tela.set((OutputStream) ler(anotador, "tela"));
    try {
        var construtor = classes.loadClass("Exemplo").getDeclaredConstructor();
        construtor.setAccessible(true);
        Object exemplo = construtor.newInstance();
        var entrada = exemplo.getClass().getDeclaredMethod("main");
        entrada.setAccessible(true);
        entrada.invoke(exemplo);
    } catch (InvocationTargetException e) {
        r.problema(secao, "o exemplo caiu: " + e.getCause());
    }
    r.certos += (int) ler(anotador, "certos");
    for (Object p : (List<?>) ler(anotador, "problemas")) {
        r.problema(secao, p.toString());
    }

    // Cada linha "não compila" volta ao programa, sozinha, e precisa causar um erro.
    for (int b = 0; b < grupo.size(); b++) {
        for (int n : traduzir(grupo.get(b), -1).recusadas) {
            r.recusas++;
            var erros = compilar(grupo, new Recusada(b, n)).erros.stream().filter(d -> d.getKind() == Diagnostic.Kind.ERROR).toList();
            String codigo = grupo.get(b).split("\n")[n].strip();
            if (erros.isEmpty()) {
                r.problema(secao, "compila, mas o texto diz que não: " + codigo);
            } else if (verErros) {
                r.saida.append("seção ").append(secao).append(": ").append(codigo).append("\n      ").append(erros.getFirst().getMessage(null).replace("\n", "\n      ")).append("\n");
            }
        }
    }
}

Object ler(Class<?> classe, String campo) throws Exception {
    var f = classe.getDeclaredField(campo);
    f.setAccessible(true);
    return f.get(null);
}

Programa compilar(List<String> grupo, Recusada ligada) {
    StringBuilder imports = new StringBuilder(), membros = new StringBuilder(), comandos = new StringBuilder();
    for (int b = 0; b < grupo.size(); b++) {
        var t = traduzir(grupo.get(b), ligada != null && ligada.bloco == b ? ligada.linha : -1);
        imports.append(t.imports);
        membros.append(t.membros);
        comandos.append(t.comandos);
    }
    String codigo = imports + "\n" + membros + "\nvoid main() throws Throwable {\n" + comandos + "\n}\n";
    var erros = new DiagnosticCollector<JavaFileObject>();
    var classes = new HashMap<String, byte[]>();
    var memoria = new ForwardingJavaFileManager<JavaFileManager>(biblioteca.get()) {
        @Override
        public JavaFileObject getJavaFileForOutput(Location local, String nome, JavaFileObject.Kind tipo, FileObject irmao) {
            return new SimpleJavaFileObject(URI.create("mem:///" + nome + ".class"), tipo) {
                @Override
                public OutputStream openOutputStream() {
                    return new ByteArrayOutputStream() {
                        @Override
                        public void close() {
                            classes.put(nome, toByteArray());
                        }
                    };
                }
            };
        }
    };
    var opcoes = List.of("-Xlint:rawtypes,unchecked", "-Xdiags:verbose");
    compilador.getTask(null, memoria, erros, opcoes, null, List.of(fonte("__A", ANOTADOR), fonte("Exemplo", codigo))).call();
    var graves = erros.getDiagnostics().stream().filter(d -> d.getKind() != Diagnostic.Kind.NOTE).toList();
    return new Programa(graves.stream().anyMatch(d -> d.getKind() == Diagnostic.Kind.ERROR) ? Map.of() : classes, graves, codigo);
}

JavaFileObject fonte(String nome, String codigo) {
    return new SimpleJavaFileObject(URI.create("mem:///" + nome + ".java"), JavaFileObject.Kind.SOURCE) {
        @Override
        public CharSequence getCharContent(boolean ignorar) {
            return codigo;
        }
    };
}

// Separa o que fica dentro do main do que fica ao lado dele, e troca as linhas com resultado por chamadas ao anotador.
Traducao traduzir(String bloco, int ligada) {
    var t = new Traducao(new StringBuilder(), new StringBuilder(), new StringBuilder(), new ArrayList<>(), new ArrayList<>(), new ArrayList<>());
    String[] linhas = bloco.split("\n", -1);
    boolean temComandos = false;
    for (int n = 0; n < linhas.length; ) {
        int inicio = n++;
        if (linhas[inicio].isEmpty()) {
            continue;
        }
        if (linhas[inicio].startsWith("//")) {
            while (n < linhas.length && linhas[n].startsWith("//")) {
                n++;
            }
            var notas = List.of(linhas).subList(inicio, n).stream().map(l -> l.length() > 3 ? l.substring(3) : "").toList();
            if (inicio > 0 && linhas[inicio - 1].isEmpty()) {
                if (!temComandos && bloco.contains("static void main(")) {
                    t.comandos.append(bloco.replaceAll("(?s).*?class (\\w+).*", "$1.main(new String[0]);\n"));
                }
                t.comandos.append("__A.tudo(" + texto(String.join("\n", notas)) + ");\n");
            } else {
                t.soltos.addAll(notas);
            }
            continue;
        }
        // Um pedaço vai de uma linha na margem até a próxima. As que começam fechando algo são continuação.
        while (n < linhas.length && (linhas[n].isEmpty() || linhas[n].startsWith(" ") || linhas[n].startsWith("}") || linhas[n - 1].matches("@(?!interface)\\w+.*"))) {
            if (linhas[n].isEmpty() && (n + 1 == linhas.length || !linhas[n + 1].startsWith(" "))) {
                break;
            }
            n++;
        }
        String[] pedaco = Arrays.copyOfRange(linhas, inicio, n);
        // As linhas de dentro: as da margem são tratadas com o pedaço inteiro.
        for (int i = 0; i < pedaco.length - 1; i++) {
            pedaco[i] = linhaDeDentro(pedaco[i], inicio + i, ligada, t);
        }
        String todo = String.join("\n", pedaco);
        var m = NOTA.matcher(todo);
        String parte = m.matches() ? m.group(1) : todo, nota = m.matches() ? m.group(2) : "";
        boolean instrucao = parte.endsWith(";") || COMANDO.matcher(parte).matches();
        if (parte.startsWith("import ")) {
            t.imports.append(parte).append("\n");
        } else if (parte.equals("void main() {") || parte.startsWith("void main() {")) {
            t.membros.append(parte.replaceFirst("main", "__main")).append("\n");
            t.comandos.append("__main();\n");
            temComandos = true;
        } else if (TIPO.matcher(parte).matches() || METODO.matcher(parte).matches()) {
            if (nota.startsWith("não compila")) {
                t.recusadas.add(n - 1);
                if (n - 1 != ligada) {
                    continue;
                }
            }
            t.membros.append(parte).append("\n");
        } else {
            temComandos = true;
            String c = texto(parte), v = texto(nota);
            if (nota.startsWith("não compila")) {
                t.recusadas.add(n - 1);
                t.comandos.append(n - 1 != ligada ? "" : instrucao ? parte + "\n" : "__A.valor(" + c + ", " + parte + ", \"\");\n");
            } else if (nota.startsWith("o javac avisa")) {
                t.avisos.add(parte.strip());
                t.comandos.append(parte).append("\n");
            } else if (nota.isEmpty()) {
                t.comandos.append(parte).append("\n");
            } else if (!instrucao) {
                t.comandos.append("try { __A.valor(" + c + ", " + parte + ", " + v + "); } catch (Throwable __e) { __A.erro(" + c + ", __e, " + v + "); }\n");
            } else if (EXCECAO.matcher(nota).matches()) {
                t.comandos.append("try { " + parte + " __A.valor(" + c + ", \"não caiu\", " + v + "); } catch (Throwable __e) { __A.erro(" + c + ", __e, " + v + "); }\n");
            } else if (CHAMADA.matcher(parte).matches()) {
                t.comandos.append("__A.antes(); " + parte + " __A.saida(" + c + ", " + v + ");\n");
            } else {
                t.comandos.append(parte).append("\n");
                t.soltos.add(nota);
            }
        }
    }
    return t;
}

String linhaDeDentro(String linha, int n, int ligada, Traducao t) {
    var m = NOTA.matcher(linha);
    if (!m.matches()) {
        if (linha.strip().startsWith("//")) {
            t.soltos.add(linha.strip().substring(2).strip());
        }
        return linha;
    }
    if (m.group(2).startsWith("não compila")) {
        t.recusadas.add(n);
        return n == ligada ? m.group(1) : "";
    }
    if (m.group(1).strip().matches("(IO|System\\.out)\\.println\\(.*\\);")) {
        return m.group(1) + " __A.contem(" + texto(m.group(1).strip()) + ", " + texto(m.group(2)) + ");";
    }
    t.soltos.add(m.group(2));
    return m.group(1);
}

String texto(String t) {
    return '"' + t.replace("\\", "\\\\").replace("\"", "\\\"").replace("\n", "\\n") + '"';
}

List<Secao> secoes(Path arquivo) throws IOException {
    var secoes = new ArrayList<Secao>();
    var bloco = new ArrayList<String>();
    var linhas = new ArrayList<>(Files.readAllLines(arquivo));
    linhas.add("fim");
    for (String linha : linhas) {
        if (linha.startsWith("    ") || (linha.isBlank() && !bloco.isEmpty())) {
            bloco.add(linha.length() > 4 ? linha.substring(4) : "");
            continue;
        }
        if (!bloco.isEmpty()) {
            secoes.getLast().blocos.add(String.join("\n", bloco).stripTrailing());
            bloco.clear();
        }
        if (linha.startsWith("## ")) {
            secoes.add(new Secao(linha.split(" ")[1], new ArrayList<>()));
        }
    }
    return secoes;
}
