// Compila e roda os exemplos da apostila de C#, e compara com o resultado escrito depois do //.
//
// Uso: python3 conferir.py csharp, ou, para ver também os erros de compilação: python3 conferir.py csharp --erros
//
// Confere, dentro de cada seção:
//     9 / 4                       // 2                 quanto vale a expressão, sem ponto e vírgula
//     Console.WriteLine("oi");    // oi                o que foi mostrado na tela
//     int.Parse("oi")             // FormatException   a exceção
//     int dia = "dez";            // não compila       o compilador precisa mesmo recusar
// e também a saída inteira, quando ela vem em comentários depois do código. Os comentários que não são
// resultado aparecem no fim, para ninguém achar que foram conferidos.

#:property PublishAot=false

using System.Globalization;
using System.Reflection;
using System.Text;
using System.Text.RegularExpressions;
using Microsoft.CodeAnalysis;
using Microsoft.CodeAnalysis.CSharp;
using Microsoft.CodeAnalysis.CSharp.Syntax;

const string Usings = """
    global using System; global using System.IO; global using System.Linq; global using System.Net.Http;
    global using System.Collections.Generic; global using System.Threading; global using System.Threading.Tasks;
    """;

// Entra em cada programa. O que ele anota é lido depois que o programa acaba.
const string Anotador = """
    #nullable enable
    static class __C
    {
        public static readonly List<string> Problemas = [];
        public static int Certos;
        public static StringWriter Tela = new();
        static int inicio;

        public static void Valor(string codigo, object? valor, string esperado) => Comparar(codigo, Mostrar(valor), esperado);
        public static void Antes() => inicio = Tela.ToString().Length;
        public static void Saida(string codigo, string esperado) => Comparar(codigo, Tela.ToString()[inicio..].Trim(), esperado);
        public static void Contem(string codigo, string esperado) =>
            Comparar(codigo, Tela.ToString().Split('\n').Contains(esperado) ? esperado : Tela.ToString(), esperado);
        public static void Erro(string codigo, Exception e, string esperado) => Comparar(codigo, e.GetType().Name, esperado);
        public static void Tudo(string esperado)
        {
            Comparar("a saída do bloco", string.Join("\n", Tela.ToString().TrimEnd('\n').Split('\n').Select(l => l.TrimEnd())), esperado);
            Tela.GetStringBuilder().Clear();
        }

        static void Comparar(string codigo, string obtido, string esperado)
        {
            Certos++;
            if (obtido != esperado) { Problemas.Add($"{codigo}\n      escrito: {esperado}\n      obtido:  {obtido}"); }
        }

        static string Mostrar(object? v) => v switch
        {
            null => "null",
            string s => $"\"{s.Replace("\n", "\\n")}\"",
            char c => $"'{c}'",
            bool b => b ? "true" : "false",
            Enum e => $"{e.GetType().Name}.{e}",
            System.Collections.IEnumerable itens => "[" + string.Join(", ", itens.Cast<object?>().Select(Mostrar)) + "]",
            IFormattable f => f.ToString(null, System.Globalization.CultureInfo.InvariantCulture),
            _ => v.ToString() ?? "null",
        };
    }
    """;

// Os avisos que o sharplings trata como erro: um exemplo não pode ter nenhum sem querer.
string[] avisosGraves = """
    CS0108 CS0114 CS0162 CS0252 CS0253 CS0472 CS0642 CS0652 CS0665 CS1717 CS1718 CS4014
    CS8509 CS8600 CS8601 CS8602 CS8603 CS8604 CS8605 CS8618 CS8625 CS8629
    """.Split((char[]?)null, StringSplitOptions.RemoveEmptyEntries);
string[] nomeRepetido = ["CS0128", "CS0136", "CS0101", "CS0111", "CS8646", "CS0102"];

CultureInfo.CurrentCulture = CultureInfo.DefaultThreadCurrentCulture = CultureInfo.GetCultureInfo("pt-BR");
var opcoes = new CSharpParseOptions(LanguageVersion.Latest);
var referencias = Directory.GetFiles(Path.GetDirectoryName(typeof(object).Assembly.Location)!, "*.dll")
    .Where(dll => Path.GetFileName(dll) is var n && (n.StartsWith("System.") || n is "netstandard.dll" or "mscorlib.dll") && !n.Contains("Native"))
    .Select(dll => (MetadataReference)MetadataReference.CreateFromFile(dll)).ToArray();
SyntaxTree[] fixas = [CSharpSyntaxTree.ParseText(Usings, opcoes), CSharpSyntaxTree.ParseText(Anotador, opcoes)];

bool verErros = args.Contains("--erros");
int blocos = 0, certos = 0, recusas = 0, ruins = 0;
var soltos = new List<string>();
var telaReal = Console.Out;

foreach (var secao in Directory.GetFiles(args[0], "*.md").Order().SelectMany(Secoes))
{
    blocos += secao.Blocos.Count;
    // Os blocos de uma seção dividem os nomes. Quando um repete um nome, começa ali um programa novo.
    var grupo = new List<string>();
    foreach (string bloco in secao.Blocos)
    {
        if (grupo.Count > 0 && Compilar([.. grupo, bloco]).GetDiagnostics().Any(d => nomeRepetido.Contains(d.Id)))
        {
            Conferir(secao.Numero, grupo);
            grupo.Clear();
        }
        grupo.Add(bloco);
    }
    if (grupo.Count > 0) { Conferir(secao.Numero, grupo); }
}

soltos.ForEach(Console.WriteLine);
Console.WriteLine($"{blocos} blocos de código, {certos} resultados conferidos, {recusas} linhas que não compilam, {ruins} problemas");
return ruins > 0 ? 1 : 0;

void Problema(string secao, string texto)
{
    ruins++;
    Console.WriteLine($"seção {secao}: {texto}\n");
}

void Conferir(string secao, List<string> grupo)
{
    var programa = Compilar(grupo);
    var erros = programa.GetDiagnostics().Where(d => d.Severity == DiagnosticSeverity.Error || avisosGraves.Contains(d.Id)).ToList();
    foreach (var d in erros)
    {
        string linha = d.Location.SourceTree?.GetText().Lines[d.Location.GetLineSpan().StartLinePosition.Line].ToString().Trim() ?? "";
        Problema(secao, $"{d.Id} {d.GetMessage()}\n      {linha}");
    }
    soltos.AddRange(grupo.SelectMany(b => Traduzir(b).Soltos).Select(s => $"seção {secao}: comentário comum, não conferido: {s}"));
    if (programa.GetDiagnostics().Any(d => d.Severity == DiagnosticSeverity.Error)) { return; }

    using var memoria = new MemoryStream();
    programa.Emit(memoria);
    var montado = Assembly.Load(memoria.ToArray());
    var anotador = montado.GetType("__C")!;
    Console.SetOut((StringWriter)anotador.GetField("Tela")!.GetValue(null)!);
    Console.SetIn(new StringReader("Ana\n20\n"));
    Exception? queda = null;
    try
    {
        var entrada = montado.EntryPoint!;
        entrada.Invoke(null, entrada.GetParameters().Length == 0 ? null : [Array.Empty<string>()]);
    }
    catch (TargetInvocationException e) { queda = e.InnerException; }
    Console.SetOut(telaReal);
    if (queda is not null) { Problema(secao, $"o exemplo caiu: {queda.GetType().Name}: {queda.Message}"); }
    certos += (int)anotador.GetField("Certos")!.GetValue(null)!;
    foreach (string p in (List<string>)anotador.GetField("Problemas")!.GetValue(null)!) { Problema(secao, p); }

    // Cada linha "não compila" volta ao programa, sozinha, e precisa causar um erro.
    for (int b = 0; b < grupo.Count; b++)
    {
        foreach (int n in Traduzir(grupo[b]).Recusadas)
        {
            recusas++;
            var com = Compilar(grupo, (b, n)).GetDiagnostics().Where(d => d.Severity == DiagnosticSeverity.Error).ToList();
            string codigo = grupo[b].Split('\n')[n].Trim();
            if (com.Count == 0) { Problema(secao, $"compila, mas o texto diz que não: {codigo}"); }
            else if (verErros) { Console.WriteLine($"seção {secao}: {codigo}\n      {com[0].Id} {com[0].GetMessage()}"); }
        }
    }
}

CSharpCompilation Compilar(List<string> grupo, (int Bloco, int Linha)? ligada = null)
{
    StringBuilder usings = new(), comandos = new(), tipos = new();
    for (int b = 0; b < grupo.Count; b++)
    {
        var traducao = Traduzir(grupo[b], ligada?.Bloco == b ? ligada.Value.Linha : -1);
        var raiz = CSharpSyntaxTree.ParseText(traducao.Codigo, opcoes).GetCompilationUnitRoot();
        usings.AppendLine(raiz.Usings.ToFullString());
        foreach (var membro in raiz.Members) { (membro is GlobalStatementSyntax ? comandos : tipos).AppendLine(membro.ToFullString()); }
        comandos.AppendLine(raiz.EndOfFileToken.LeadingTrivia.ToFullString());
    }
    // Só com classes, e sem um Main, o exemplo não teria por onde começar.
    string comeco = string.IsNullOrWhiteSpace(comandos.ToString()) && !tipos.ToString().Contains(" Main(") ? "_ = 0;" : "";
    string codigo = $"{usings}\n{comandos}\n{comeco}\n{tipos}";
    return CSharpCompilation.Create($"exemplo{Guid.NewGuid():N}", [.. fixas, CSharpSyntaxTree.ParseText(codigo, opcoes)], referencias,
        new CSharpCompilationOptions(OutputKind.ConsoleApplication, nullableContextOptions: NullableContextOptions.Enable));
}

// Troca as linhas com resultado por chamadas ao anotador.
Traducao Traduzir(string bloco, int ligada = -1)
{
    string[] linhas = bloco.Split('\n');
    var codigo = new StringBuilder();
    var recusadas = new List<int>();
    var comentarios = new List<string>();
    for (int n = 0; n < linhas.Length; n++)
    {
        string linha = linhas[n];
        if (linha.StartsWith("// ") && n > 0 && linhas[n - 1] == "")
        {
            int fim = n;
            while (fim < linhas.Length && linhas[fim].StartsWith("//")) { fim++; }
            string esperado = string.Join("\n", linhas[n..fim].Select(l => l.Length > 3 ? l[3..] : ""));
            codigo.AppendLine($"__C.Tudo({Texto(esperado)});");
            n = fim - 1;
            continue;
        }
        var m = Formas.Nota().Match(linha);
        if (!m.Success)
        {
            codigo.AppendLine(linha);
            if (Formas.Solto().Match(linha) is { Success: true } s) { comentarios.Add(s.Groups[1].Value); }
            continue;
        }
        string parte = m.Groups[1].Value, nota = m.Groups[2].Value, c = Texto(parte.Trim());
        bool completa = ";{,".Contains(parte[^1]) || (parte[^1] == '}' && SyntaxFactory.ParseExpression(parte).ContainsDiagnostics), naMargem = parte[0] != ' ';
        if (nota.StartsWith("não compila"))
        {
            recusadas.Add(n);
            codigo.AppendLine(n != ligada ? "" : completa ? parte : $"__C.Valor({c}, {parte}, \"\");");
        }
        else if (!completa && naMargem)
        {
            codigo.AppendLine($"try {{ __C.Valor({c}, {parte}, {Texto(nota)}); }} catch (Exception __e) {{ __C.Erro({c}, __e, {Texto(nota)}); }}");
        }
        else if (naMargem && nota.EndsWith("Exception"))
        {
            codigo.AppendLine($"try {{ {parte} __C.Valor({c}, \"não caiu\", {Texto(nota)}); }} catch (Exception __e) {{ __C.Erro({c}, __e, {Texto(nota)}); }}");
        }
        else if (naMargem && SyntaxFactory.ParseStatement(parte) is ExpressionStatementSyntax { Expression: InvocationExpressionSyntax or AwaitExpressionSyntax })
        {
            codigo.AppendLine($"__C.Antes(); {parte} __C.Saida({c}, {Texto(nota)});");
        }
        else if (parte.Trim().StartsWith("Console.WriteLine("))
        {
            codigo.AppendLine($"{parte} __C.Contem({c}, {Texto(nota)});");
        }
        else
        {
            codigo.AppendLine(parte);
            comentarios.Add(nota);
        }
    }
    return new(codigo.ToString(), recusadas, comentarios);
}

static string Texto(string t) => SymbolDisplay.FormatLiteral(t, quote: true);

static IEnumerable<Secao> Secoes(string arquivo)
{
    Secao? atual = null;
    var bloco = new List<string>();
    foreach (string linha in File.ReadLines(arquivo).Append("fim"))
    {
        if (linha.StartsWith("    ") || (linha.Trim() == "" && bloco.Count > 0))
        {
            bloco.Add(linha.Length > 4 ? linha[4..] : "");
            continue;
        }
        if (bloco.Count > 0)
        {
            atual!.Blocos.Add(string.Join("\n", bloco).TrimEnd());
            bloco.Clear();
        }
        if (linha.StartsWith("## "))
        {
            if (atual is not null) { yield return atual; }
            atual = new(linha.Split(' ')[1], []);
        }
    }
    if (atual is not null) { yield return atual; }
}

record Secao(string Numero, List<string> Blocos);

record Traducao(string Codigo, List<int> Recusadas, List<string> Soltos);

static partial class Formas
{
    [GeneratedRegex(@"^(.*?\S)\s{2,}// (.*)$")]
    public static partial Regex Nota();

    [GeneratedRegex(@"^\s*(//.*|/\*.*)$")]
    public static partial Regex Solto();
}
