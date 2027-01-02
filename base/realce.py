"""O realce do código. Dentro de um texto ou de um comentário, nada mais é colorido.

As classes, em base/estilo.css: p palavra da linguagem, k tipo da linguagem, c classe, t texto, n número e r comentário."""

import keyword
import re
from html import escape

PYTHON = re.compile(
    r"""
    (?P<t>[fr]?(?:"(?:\\.|[^"\\\n])*"|'(?:\\.|[^'\\\n])*'))
    |(?P<r>\#.*)
    |(?P<p>\b(?:PALAVRAS)\b|^[ ]*(?:match|case)\b(?=.*:$))
    |(?P<c>\b[A-Z]\w*|@\w+)
    |(?P<n>\b\d[\d_]*(?:\.\d+)?\b)
    """.replace("PALAVRAS", "|".join(keyword.kwlist)),
    re.VERBOSE | re.MULTILINE,
)

PALAVRAS_CS = """abstract and as async await base break case catch checked class const continue default do else enum false finally
for foreach get if in init interface internal is lock namespace new not null or out override params private protected public
readonly record ref return sealed set static struct switch this throw true try using virtual when where while with yield"""
TIPOS_CS = "bool byte char decimal double dynamic float int long object short string uint ulong var void"

# Um nome com maiúscula só é uma classe pela posição: "new Gato", "class Gato", "Gato rex", "Console." ou "List<".
CSHARP = re.compile(
    r"""
    (?P<r>//.*|/\*[\s\S]*?\*/)
    |(?P<t>\$"(?:\{\{|\}\}|\{[^{}]*\}|\\.|[^"\\{}\n])*"|@"[^"]*"|"(?:\\.|[^"\\\n])*"|'(?:\\.|[^'\\\n])')
    |(?P<p>\b(?:PALAVRAS)\b)
    |(?P<k>\b(?:TIPOS)\b)
    |(?P<c>(?<=\bnew\ )[A-Z]\w*|(?<=\bclass\ )[A-Z]\w*|(?<=\bstruct\ )[A-Z]\w*|(?<=\brecord\ )[A-Z]\w*|(?<=\benum\ )[A-Z]\w*
        |(?<=\binterface\ )[A-Z]\w*|(?<=\w\ :\ )[A-Z]\w*|(?<=[<(\[,]\ )[A-Z]\w*(?=\ \w)|(?<![.\w])[A-Z]\w*(?=[.\[?>]|\ [A-Za-z_]\w*\b(?<!\bis)(?<!\bwith)|<[^<>()]*>(?!\()))
    |(?P<n>\b\d[\d_]*(?:\.\d+)?[mLfd]?\b)
    """.replace("PALAVRAS", "|".join(PALAVRAS_CS.split())).replace("TIPOS", "|".join(TIPOS_CS.split())),
    re.VERBOSE | re.MULTILINE,
)

PALAVRAS_JAVA = """abstract assert break case catch class continue default do else enum extends final finally for if implements import instanceof
interface new non-sealed null package permits private protected public record return sealed static super switch synchronized this throw throws
try when while yield true false"""
TIPOS_JAVA = "boolean byte char double float int long short var void"

# Um nome com maiúscula é uma classe, menos as constantes, em maiúsculas (COPAS), e um método com o nome errado, como em "String Som()".
JAVA = re.compile(
    r"""
    (?P<r>//.*|/\*[\s\S]*?\*/)
    |(?P<t>\"{3}[\s\S]*?\"{3}|"(?:\\.|[^"\\\n])*"|'(?:\\.|[^'\\\n])*')
    |(?P<p>\b(?:PALAVRAS)\b)
    |(?P<k>\b(?:TIPOS)\b)
    |(?P<c>@[A-Z]\w*|(?<![.\w])(?<!String\ )(?:IO|[A-Z](?:\w*[a-z]\w*)?)\b)
    |(?P<n>\b\d[\d_]*(?:\.\d+)?[LlFfDd]?\b)
    """.replace("PALAVRAS", "|".join(PALAVRAS_JAVA.split())).replace("TIPOS", "|".join(TIPOS_JAVA.split())),
    re.VERBOSE | re.MULTILINE,
)

PALAVRAS_CPP = """break case catch class const constexpr continue default delete do else enum explicit false for friend if inline namespace new
noexcept nullptr operator override private protected public return sizeof static static_cast struct switch template this throw true try typename
using virtual while"""
TIPOS_CPP = "auto bool char double float int long short signed unsigned void"

# O que é da biblioteca leva o std:: junto. Os números vêm antes dos textos, porque as aspas simples também separam milhares.
CPP = re.compile(
    r"""
    (?P<r>//.*|/\*[\s\S]*?\*/)
    |(?P<n>\b\d[\d']*(?:\.\d+)?(?:LL|[LUuFf])?\b)
    |(?P<t>(?<=\#include\ )[<"][\w./]+[>"]|"(?:\\.|[^"\\\n])*"|'(?:\\.|[^'\\\n])')
    |(?P<p>\#include|\b(?:PALAVRAS)\b)
    |(?P<k>\b(?:TIPOS)\b)
    |(?P<c>\bstd::(?:\w+::)*\w+|(?<![.\w])[A-Z](?:\w*[a-z]\w*)?\b)
    """.replace("PALAVRAS", "|".join(PALAVRAS_CPP.split())).replace("TIPOS", "|".join(TIPOS_CPP.split())),
    re.VERBOSE | re.MULTILINE,
)

# Na apostila de C++ avançado aparecem mais palavras da linguagem. Ficam só lá, para a outra não mudar.
CPP_AVANCADO = re.compile(
    CPP.pattern.replace("|".join(PALAVRAS_CPP.split()), "|".join(PALAVRAS_CPP.split() + """alignas alignof co_await co_return co_yield concept consteval
    constinit decltype final mutable noexcept requires static_assert thread_local typename union""".split())),
    re.VERBOSE | re.MULTILINE,
)

PALAVRAS_GO = """break case chan const continue default defer else fallthrough for func go goto if import interface iota map package range return
select struct switch type var true false nil"""
TIPOS_GO = """any bool byte comparable error float32 float64 int int8 int16 int32 int64 rune string uint uint8 uint16 uint32 uint64"""
PACOTES_GO = "atomic bufio cmp errors fmt io maps math os slices strconv strings sync time utf8"

# Em Go, a maiúscula só diz que o nome é público. Um tipo se reconhece pela posição: "type Gato", "Gato{", "*Gato", "[]Gato", "(g Gato)".
GO = re.compile(
    r"""
    (?P<r>//.*|/\*[\s\S]*?\*/)
    |(?P<t>"(?:\\.|[^"\\\n])*"|`[^`]*`|'(?:\\.|[^'\\\n])+')
    |(?P<c>\b(?:PACOTES)(?=\.[A-Za-z])|(?<=\btype\ )\w+|(?<![.\w])[A-Z]\w*(?=\{|\[[A-Za-z]+\]|\ (?:struct|interface)\b)|(?<=[*&\]])[A-Z]\w*
        |(?<=\w\ )(?<!\bvar\ )[A-Z]\w*(?=[,)\]]|\ [={]|$)|(?<=\)\ )[A-Z]\w*(?=\ \{)|(?<=struct\ \{\n)[ ]+[A-Z]\w*$|(?<=[\[(,\ ])T(?=[\],)\s]))
    |(?P<p>\b(?:PALAVRAS)\b)
    |(?P<k>\b(?:TIPOS)\b)
    |(?P<n>\b\d[\d_]*(?:\.\d+)?\b)
    """.replace("PALAVRAS", "|".join(PALAVRAS_GO.split())).replace("TIPOS", "|".join(TIPOS_GO.split())).replace("PACOTES", "|".join(PACOTES_GO.split())),
    re.VERBOSE | re.MULTILINE,
)

PALAVRAS_COBOL = """ACCEPT ACCESS ADD ADVANCING AFTER ALL ALSO AND ASCENDING ASSIGN AT BY CALL CANCEL CLOSE COMMA COMPUTE CONFIGURATION CONTENT CONTINUE
CONVERTING COPY CYCLE DATA DATE DAY-OF-WEEK DECIMAL-POINT DELETE DELIMITED DEPENDING DESCENDING DISPLAY DIVIDE DIVISION DUPLICATES DYNAMIC ELSE END
END-ADD END-CALL END-COMPUTE END-DIVIDE END-EVALUATE END-IF END-MULTIPLY END-PERFORM END-READ END-SEARCH END-STRING END-SUBTRACT END-UNSTRING
END-WRITE ENVIRONMENT ERROR EVALUATE EXIT EXTEND FD FILE FILE-CONTROL FIRST FOR FROM FUNCTION GIVING GO GOBACK GREATER I-O IDENTIFICATION IF IN
INDEXED INITIALIZE INPUT INPUT-OUTPUT INSPECT INTO INVALID IS KEY LEADING LENGTH LINE LINKAGE MODE MOVE MULTIPLY NEAREST-EVEN NEXT NO NOT OCCURS OF
ON OPEN OPTIONAL OR ORDER ORGANIZATION OTHER OUTPUT OVERFLOW PERFORM PROCEDURE PROGRAM PROGRAM-ID RANDOM READ RECORD REDEFINES REFERENCE REMAINDER
REPLACING REWRITE ROUNDED RUN SD SEARCH SECTION SELECT SEPARATE SEQUENTIAL SET SIGN SIZE SORT SPACE SPACES SPECIAL-NAMES STATUS STOP STRING SUBTRACT TALLYING TEST
THAN THRU TIME TIMES TO TRUE UNSTRING UNTIL UP USING VALUE VARYING WHEN WITH WORKING-STORAGE WRITE YYYYMMDD ZERO ZEROS"""

# Um nome tem hífens e algarismos, e por isso uma palavra da linguagem só vale inteira. A classe é o nome de um parágrafo ou de uma função.
COBOL = re.compile(
    r"""
    (?P<r>\*>.*|^\d{6}(?:\*.*)?)
    |(?P<t>"[^"\n]*"|'[^'\n]*'|==.*?==)
    |(?P<k>\bPIC\ +\S+?(?=\.?(?:\s|$))|(?<![\w-])(?:COMP-3|COMP|FILLER)(?![\w-]))
    |(?P<p>(?<![\w-])(?:PALAVRAS)(?![\w-]))
    |(?P<c>^[ ]*(?!(?:PALAVRAS)\.)[A-Z][\w-]*(?=\.$)|(?<=\bPERFORM\ )[A-Z][\w-]*|(?<=\bFUNCTION\ )[A-Z][\w-]*)
    |(?P<n>(?<![\w-])[+-]?\d+(?:[.,]\d+)?(?![\w-]))
    """.replace("PALAVRAS", "|".join(sorted(PALAVRAS_COBOL.split(), key=len, reverse=True))),
    re.VERBOSE | re.MULTILINE | re.IGNORECASE,
)

PALAVRAS_RUST = """as async await break const continue crate dyn else enum false fn for if impl in let loop match mod move mut pub ref return
self static struct super trait true type use where while"""
TIPOS_RUST = "bool char str i8 i16 i32 i64 i128 isize u8 u16 u32 u64 u128 usize f32 f64"

# 'a' é uma letra, e 'a sozinho é um tempo de vida. Um nome com maiúscula é um tipo, menos as constantes. A exclamação é parte da macro.
RUST = re.compile(
    r"""
    (?P<r>//.*|/\*[\s\S]*?\*/)
    |(?P<t>"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\\n])')
    |(?P<c>\#!?\[[^\]\n]*\]|'[a-z]\w*|\b[a-z_]+!(?=[(\[{])|(?<!\w)[A-Z](?:\w*[a-z]\w*)?\b)
    |(?P<p>\b(?:PALAVRAS)\b)
    |(?P<k>\b(?:TIPOS)\b)
    |(?P<n>\b\d[\d_]*(?:\.\d+)?(?:_?[iuf](?:8|16|32|64))?\b)
    """.replace("PALAVRAS", "|".join(PALAVRAS_RUST.split())).replace("TIPOS", "|".join(TIPOS_RUST.split())),
    re.VERBOSE | re.MULTILINE,
)

# Na apostila de Rust avançado, unsafe e union também são palavras da linguagem.
RUST_AVANCADO = re.compile(RUST.pattern.replace("|use|", "|use|unsafe|union|"), re.VERBOSE | re.MULTILINE)

PALAVRAS_C = """break case const continue default do else enum extern for goto if inline register restrict return sizeof static struct switch typedef
typeof union volatile while NULL true false _Alignas _Alignof _Generic _Static_assert _Thread_local"""
TIPOS_C = "bool char double float int long short signed unsigned void"

# As linhas do preprocessador contam como palavras. Dos tipos que não são da linguagem, os da biblioteca são poucos, e os seus têm maiúscula e minúscula.
C = re.compile(
    r"""
    (?P<r>//.*|/\*[\s\S]*?\*/)
    |(?P<t>(?<=\#include\ )[<"][\w./]+[>"]|"(?:\\.|[^"\\\n])*"|'(?:\\.|[^'\\\n])+')
    |(?P<n>\b(?:0x[\da-fA-F]+|\d+(?:\.\d+)?)(?:[uU]?[lL]{0,2}|[fF])\b)
    |(?P<p>^[ ]*\#\w+|\b(?:PALAVRAS)\b)
    |(?P<k>\b(?:TIPOS)\b)
    |(?P<c>\bFILE\b|\b(?:size|u?int\d+)_t\b|\bva_list\b|(?<![.\w])[A-Z]\w*[a-z]\w*\b)
    """.replace("PALAVRAS", "|".join(PALAVRAS_C.split())).replace("TIPOS", "|".join(TIPOS_C.split())),
    re.VERBOSE | re.MULTILINE,
)

PALAVRAS_BASH = "if then elif else fi for while until done case esac function"
COMANDOS_BASH = "break continue declare exit export getopts local mapfile read return set shift shopt source trap unset wait"

# O # só começa um comentário no começo de uma palavra: não em $#, em ${#x} nem em rio#lago. O "do" só vale depois de um ; ou no começo da linha.
# Um texto entre aspas duplas pode ter um $( ) com outras aspas dentro. A classe é o nome de uma variável, ao criar e ao usar.
BASH = re.compile(
    r"""
    (?P<r>(?<![^\s;(])\#.*)
    |(?P<t>'[^']*'|"(?:\\[\s\S]|\$\((?:[^()"]|"[^"]*"|\([^()]*\))*\)|[^"\\])*"|(?:(?<=<<\ FIM\n)|(?<=<<\ 'FIM'\n))[\s\S]*?(?=^[ ]*FIM$)|\\.)
    |(?P<c>\$\{[^}\n]*\}|\$[A-Za-z_]\w*|\$[\d@*\#?!$]|\bIFS(?==)|(?<![\w$./"-])(?<!\[\ )[A-Za-z_]\w*(?=\+?=(?!\ )|\[[^\]\s]*\]\+?=))
    |(?P<p>(?<![\w$./-])(?:PALAVRAS)(?![\w.-])|(?:(?<=;\ )|^[ ]*)do\b|(?<=[\w"]\ )in\b|(?<!\S)(?:\[\[|\]\])(?=[\s;]|$))
    |(?P<k>(?<![\w$./-])(?:COMANDOS)(?![\w./=-]))
    |(?P<n>(?<![\w.,:$/*+&-])\d+(?:\.\d+)?(?![\w.,:/*+<>-]))
    """.replace("PALAVRAS", "|".join(PALAVRAS_BASH.split())).replace("COMANDOS", "|".join(COMANDOS_BASH.split())),
    re.VERBOSE | re.MULTILINE,
)

# Na apostila de Linux, a palavra é o nome do programa, no começo, depois de um cano ou de um sudo, e a classe é uma variável.
LINUX = re.compile(
    r"""
    (?P<r>(?<!\S)\#.*)
    |(?P<t>'[^']*'|"[^"]*")
    |(?P<c>\$\w+|\b[A-Z_]+(?==))
    |(?P<p>(?:^[ ]*|(?<=\|\ )|(?<=&&\ )|(?<=sudo\ )|(?<=sudo\ -u\ maria\ )|(?<=LC_ALL=C\ ))[a-z~./][\w./~-]*(?!\S))
    |(?P<k>(?<=\s)-{1,2}[A-Za-z0-9+][\w+-]*)
    """,
    re.VERBOSE | re.MULTILINE,
)

PALAVRAS_SQL = """ABORT ADD AFTER ALL ALTER ANALYZE AND AS ASC BEFORE BEGIN BETWEEN BY CASCADE CASE CAST CHECK COLUMN COMMIT CONFLICT CONSTRAINT CREATE
CROSS CURRENT CURRENT_DATE CURRENT_TIMESTAMP DEFAULT DEFERRED DELETE DESC DISTINCT DO DROP EACH ELSE END EXCEPT EXISTS EXPLAIN FIRST FOLLOWING FOR FOREIGN FROM
FULL GROUP HAVING IF IN INDEX INNER INSERT INTERSECT INTO IS JOIN KEY LAST LEFT LIKE LIMIT NOT NOTHING NULL NULLS OFFSET ON OR ORDER OUTER OVER
PARTITION PLAN PRECEDING PRIMARY QUERY RECURSIVE REFERENCES RELEASE RENAME REPLACE RIGHT ROLLBACK ROW ROWS SAVEPOINT SELECT SET STRICT TABLE THEN TO
TRANSACTION TRIGGER UNBOUNDED UNION UNIQUE UPDATE VALUES VIEW WHEN WHERE WINDOW WITH WITHOUT"""

# As palavras da linguagem valem em maiúsculas, que é como a apostila as escreve. A classe é uma função: um nome em maiúsculas seguido de um parêntese.
SQL = re.compile(
    r"""
    (?P<r>--.*|/\*[\s\S]*?\*/)
    |(?P<t>'(?:[^']|'')*')
    |(?P<c>\b(?!(?:AND|AS|BY|CHECK|EXISTS|FROM|IN|KEY|NOT|ON|OR|OVER|SELECT|UNIQUE|VALUES|WHERE|WHEN)\b)[A-Z][A-Z_]+(?=\())
    |(?P<p>\b(?:PALAVRAS)\b)
    |(?P<k>\b(?:BLOB|INTEGER|NUMERIC|REAL|TEXT|VARCHAR|DATE)\b)
    |(?P<n>(?<![\w.])\d+(?:\.\d+)?\b)
    """.replace("PALAVRAS", "|".join(PALAVRAS_SQL.split())),
    re.VERBOSE | re.MULTILINE,
)

PALAVRAS_JS = """async await break case catch class const continue default delete do else export extends false finally for function if import in
instanceof let new null return super switch this throw true try typeof undefined var void while yield"""

# Depois de um ponto, um nome é sempre um campo, até "default". As palavras of, from, as, get, set e static só valem no lugar certo.
# Uma barra só começa uma expressão regular onde não caberia uma divisão. As crases podem ter código, e outras crases, dentro de ${ }.
JAVASCRIPT = re.compile(
    r"""
    (?P<r>//.*|/\*[\s\S]*?\*/)
    |(?P<t>"(?:\\.|[^"\\\n])*"|'(?:\\.|[^'\\\n])*'|`(?:\\.|\$\{(?:[^{}`]|`[^`]*`|\{[^{}]*\})*\}|[^`\\])*`
        |(?:(?<=\()|(?<=[(,=:]\ ))/(?:\\.|\[(?:\\.|[^\]\\\n])*\]|[^/\\\n\[*])(?:\\.|\[(?:\\.|[^\]\\\n])*\]|[^/\\\n\[])*/[a-z]*)
    |(?P<p>(?<![\w$\#])(?<!(?<!\.)\.)(?:(?:PALAVRAS)\b(?!:)|default(?=:$)|(?<=[\w\]}]\ )of\b(?=\ )|(?<=[\w}]\ )from\b(?=\ ["'])|(?<=[\w*]\ )as\b(?=\ \w)
        |static\b(?=\ [\w\#{])|[gs]et\b(?=\ [\w\#]+\()))
    |(?P<c>(?<![\w$\#])(?<!(?<!\.)\.)(?:JSON\b|[A-Z]\w*[a-z]\w*\b))
    |(?P<n>(?<![\w$.])\d[\d_]*(?:\.\d+)?(?:e[+-]?\d+)?n?\b)
    """.replace("PALAVRAS", "|".join(PALAVRAS_JS.split())),
    re.VERBOSE | re.MULTILINE,
)

# O TypeScript é o JavaScript mais os tipos. As palavras type, is e asserts só valem no lugar certo, e uma letra maiúscula sozinha é uma lacuna.
PALAVRAS_TS = "abstract declare enum implements infer interface keyof override private protected public readonly satisfies"
TIPOS_TS = "any bigint boolean never number object string symbol unknown"
TYPESCRIPT = re.compile(
    JAVASCRIPT.pattern.replace("while|yield", "while|yield|" + "|".join(PALAVRAS_TS.split()))
    .replace(r"|static\b", r'|type\b(?=\ [A-Z{])|(?<=\w\ )is\b(?=\ \w)|asserts\b(?=\ \w)|(?<=[\]})"]\ )as\b(?=\ \w)|static\b')
    .replace(r"[A-Z]\w*[a-z]\w*\b", r"[A-Z]\w*[a-z]\w*\b|[A-Z]\b")
    + r"|(?P<k>(?<![\w$\#.])(?:TIPOS)\b(?!\??:|\())".replace("TIPOS", "|".join(TIPOS_TS.split())),
    re.VERBOSE | re.MULTILINE,
)
DENTRO_JS = re.compile(r"\\.|\$\{((?:[^{}`]|`[^`]*`|\{[^{}]*\})*)\}")

PALAVRAS_WAT = """module func param result local export import memory data global mut table elem type start then block loop if else end br br_if br_table
call call_indirect return drop select unreachable nop funcref offset align"""

# O WebAssembly escrito em texto. Um nome começa com $, e as palavras de uma instrução são ligadas por um ponto.
WAT = re.compile(
    r"""
    (?P<r>;;.*|\(;[\s\S]*?;\))
    |(?P<t>"(?:\\.|[^"\\])*")
    |(?P<c>\$[\w.]+)
    |(?P<k>\b(?:i32|i64|f32|f64|local|global|memory|table)\.\w+|\b(?:i32|i64|f32|f64)\b)
    |(?P<p>\b(?:PALAVRAS)\b)
    |(?P<n>(?<![\w$])-?\d[\d_]*(?:\.\d+)?\b)
    """.replace("PALAVRAS", "|".join(PALAVRAS_WAT.split())),
    re.VERBOSE | re.MULTILINE,
)

# Um programa de CHIP-8: o endereço, a instrução e o que ela faz.
CHIP8 = re.compile(r"(?P<r>//.*)|(?P<c>^[\dA-F]{3}:)|(?P<n>\b[\dA-F]{4}\b)", re.MULTILINE)

# No Bash, as aspas duplas não desligam o $: as variáveis e os comandos continuam coloridos lá dentro.
DENTRO_BASH = re.compile(r"\\.|\$\((?!\()(?:[^()\"]|\"[^\"]*\"|\([^()]*\))*\)|\$\{[^}\n]*\}|\$[A-Za-z_]\w*|\$[\d@*#?!$]")

PALAVRAS_PHP = """abstract and array as break case catch class clone const continue declare default do echo else elseif empty enum extends final
finally fn for foreach function global if implements include instanceof insteadof interface isset list match namespace new null or print private
protected public readonly require return self static switch throw trait true false try unset use while yield parent endforeach endif endfor"""
TIPOS_PHP = "bool callable float int iterable mixed never object string void"

# O cifrão faz parte do nome da variável. Depois de uma seta ou de ::, um nome é sempre do objeto, até "class" e "default".
PHP = re.compile(
    r"""
    (?P<r>//.*?(?=\?>|$)|\#(?!\[).*|/\*[\s\S]*?\*/)
    |(?P<t>"(?:\\.|\{\$[^{}\n]*\}|[^"\\])*"|'(?:\\.|[^'\\])*'|<<<(?P<aspa>['"]?)(?P<fim>[A-Z]+)(?P=aspa)\n[\s\S]*?\n[ ]*(?P=fim)\b)
    |(?P<c>\$\w+)
    |(?P<p>(?<![\w$\\])(?<!->)(?<!::)(?:PALAVRAS)\b(?!:[^:])|<\?(?:php|=)?|\?>|\b(?:default|else)\b(?=:))
    |(?P<k>(?<![\w$])(?<!->)(?<!::)(?:(?:TIPOS)\b(?!\()|(?!(?:PHP|INPUT|FILTER|JSON|PASSWORD|MB|ENT|ARRAY|FILE|LOCK|SORT|STR|M)_)[A-Z]\w*[a-z]\w*\b))
    |(?P<n>(?<![\w$.])\d[\d_]*(?:\.\d+)?(?:e[+-]?\d+)?\b)
    """.replace("PALAVRAS", "|".join(PALAVRAS_PHP.split())).replace("TIPOS", "|".join(TIPOS_PHP.split())),
    re.VERBOSE | re.MULTILINE,
)
# Entre aspas duplas, as variáveis são trocadas, e por isso continuam coloridas.
DENTRO_PHP = re.compile(r"\\.|\{\$[^{}]*\}|\$[A-Za-z_]\w*")
PEDACO_PHP = re.compile(r"<\?(?:php|=)?[\s\S]*?(?:\?>|\Z)")

HTML = re.compile(r"""(?P<r><!--[\s\S]*?-->)|(?P<t>"[^"\n]*"|&\w+;)|(?P<p></?[a-z][\w-]*|(?<=[\w"'\s])/?>|<!doctype[^>]*>)|(?P<k>(?<=\s)[a-z-]+(?==))""", re.MULTILINE | re.IGNORECASE)

# Antes de uma chave é um seletor, e antes de dois-pontos, uma propriedade. Uma linha solta, fora de uma regra, só tem a propriedade e o valor.
CSS = re.compile(
    r"""
    (?P<r>/\*[\s\S]*?\*/)
    |(?P<t>"[^"\n]*"|\#(?:[\da-fA-F]{3}){1,2}\b(?=[^{\n]*[;,)]))
    |(?P<k>(?:(?<=^)|(?<=[ ;{]))-{0,2}[a-z][\w-]*(?=:\ )(?![^;\n]*\{))
    |(?P<c>--[\w-]+)
    |(?P<p>@[\w-]+|(?:(?<=^)|(?<=\n))[ ]*[.\#:*a-z\d%][^{};@/\n]*?(?=\ *(?:\{|,\n)))
    |(?P<n>(?<![\w-])-?\d*\.?\d+(?:px|rem|em|fr|vw|vh|dvh|ch|deg|s|%)?(?![\w]))
    """,
    re.VERBOSE | re.MULTILINE,
)

PALAVRAS_KT = """abstract as break catch class companion const constructor continue do else enum false finally for fun if import in infix inline
interface internal is lateinit null object operator override package private protected public reified return sealed super suspend tailrec this throw
true try typealias val var vararg when while"""

# As palavras data, open, value, by, init, get e set só valem no lugar certo. Um nome com maiúscula é um tipo, menos os valores de um enum, em maiúsculas.
KOTLIN = re.compile(
    r"""
    (?P<r>//.*|/\*(?:[^*/]|\*(?!/)|/(?!\*)|/\*(?:[^*]|\*(?!/))*\*/)*\*/)
    |(?P<t>\"{3}[\s\S]*?\"{3}|"(?:\\.|\$\{(?:[^{}"]|"(?:\\.|[^"\\])*"|\{[^{}]*\})*\}|[^"\\\n])*"|'(?:\\.|[^'\\\n])+')
    |(?P<c>@[A-Z]\w*|(?<=\w)@\w+|\b\w+@(?=\ )|(?<![\w.])[A-Z](?:\w*[a-z]\w*)?\b)
    |(?P<p>(?<![\w.])(?:as\?|(?:PALAVRAS)\b(?!:)|data(?=\ (?:class|object)\b)|open(?=\ (?:class|fun|val)\b)|value(?=\ class\b)|(?<=\)\ )by\b|(?<=\w\ )by(?=\ (?:lazy|voz|\w+)\b)|init(?=\ \{)|[gs]et(?=\((?:\w+)?\)\ [={])|(?<=private\ )set\b))
    |(?P<n>(?<!\w)(?:(?<=\.\.)|(?<!\.))\d[\d_]*(?:\.\d+)?[LfF]?\b)
    """.replace("PALAVRAS", "|".join(PALAVRAS_KT.split())),
    re.VERBOSE | re.MULTILINE,
)
DENTRO_KT = re.compile(r"\\.|\$\{((?:[^{}]|\{[^{}]*\})*)\}|\$[A-Za-z_]\w*")

# O nome do comando do git é a palavra em destaque. O # só começa um resultado na margem ou depois de dois espaços: na lista do rebase, ele vem depois de um.
GIT = re.compile(
    r"""(?P<r>(?:^|(?<=  ))\#.*$)"""
    r"""|(?P<t>"[^"\n]*"|'[^'\n]*')"""
    r"""|(?P<p>^git|(?<=^git\ )[a-z][\w-]*|^(?:pick|fixup|squash|reword|drop)\b|(?<=\|\ )git\ [a-z][\w-]*)"""
    r"""|(?P<k>^[a-z]+(?=\s|$)|(?<=\|\ )[a-z]+)"""
    r"""|(?P<c>(?<=\s)--?[A-Za-z][\w-]*|^@@.*$)""",
    re.MULTILINE,
)

INSTRUCOES_X64 = """mov movzx movsx movsxd add sub inc dec neg mul imul div idiv cqo xor and or not shl shr sar rol ror cmp test jmp je jne jz jnz jg jge jl jle
ja jae jb jbe js jns jo jc lea push pop call ret leave syscall nop loop cmov[a-z]+ set[a-z]+ movsd movq"""
REGISTRADORES_X64 = r"[re]?(?:ax|bx|cx|dx|si|di|bp|sp)|[abcd]l|(?:si|di|bp|sp)l|r(?:8|9|1[0-5])[dwb]?|xmm\d+"

# No Assembly, as palavras são as instruções, e as classes, os registradores. Um rótulo fica em negrito.
ASM_X64 = re.compile(
    r"""
    (?P<r>;.*)
    |(?P<t>"[^"\n]*"|'[^'\n]*')
    |(?P<q>^\s*\.?[A-Za-z_]\w*:)
    |(?P<p>\b(?:INSTRUCOES)\b|%\w+)
    |(?P<c>(?<![\w.])%?(?:REGISTRADORES)\b)
    |(?P<k>\b(?:section|global|extern|equ|times|d[bwdq]|res[bwdq]|q?word|dword|byte)\b|(?<!\w)\.(?:data|bss|text)\b)
    |(?P<n>(?<![\w$])-?(?:0[xbo][\dA-Fa-f_]+|\d+(?:\.\d+)?)\b)
    """.replace("INSTRUCOES", "|".join(INSTRUCOES_X64.split())).replace("REGISTRADORES", REGISTRADORES_X64),
    re.VERBOSE | re.MULTILINE,
)

PALAVRAS_LUA = "and break do else elseif end false for function global goto if in local nil not or repeat return then true until while"
BIBLIOTECAS_LUA = "coroutine debug io love math os package string table utf8"

# A classe é uma biblioteca, o self, um nome com maiúscula, um campo especial (__index) e uma marca (<const>).
LUA = re.compile(
    r"""
    (?P<r>--\[\[[\s\S]*?\]\]|--.*)
    |(?P<t>"(?:\\.|[^"\\\n])*"|'(?:\\.|[^'\\\n])*'|\[\[[\s\S]*?\]\])
    |(?P<c>\b(?:BIBLIOTECAS)(?=\.\w)|\bself\b|\b__\w+|\b_G\b|<(?:const|close)>|::\w+::|\b[A-Z]\w*)
    |(?P<p>(?<![.\w])(?:PALAVRAS)\b)
    |(?P<n>\b0x[\da-fA-F]+\b|\b\d+(?:\.\d+)?\b)
    """.replace("PALAVRAS", "|".join(PALAVRAS_LUA.split())).replace("BIBLIOTECAS", "|".join(BIBLIOTECAS_LUA.split())),
    re.VERBOSE | re.MULTILINE,
)

INSTRUCOES_ARM = """mov movk movi neg add adds sub subs mul madd msub umulh umull smull sdiv udiv and orr eor bic lsl lsr asr ubfx sxt[bhw] uxt[bh]
adr adrp ldr ldrs?[bh] ldrsw str str[bh] ldp stp ldxr stxr ldaxr stlr ldadd cmp cset csel cinc cbn?z tbn?z b(?:\\.?(?:eq|ne|gt|ge|lt|le|lo|ls|hi|hs))? blr? ret eret svc hvc nop mrs msr isb
fmov fadd fsub fmul fdiv fabd fcmp fcvt fcvt[anmpz]s scvtf dup umov addv cmeq cmgt bsl"""

ASM_ARM = re.compile(
    r"""
    (?P<r>//.*)
    |(?P<t>"[^"\n]*"|'(?:\\.|[^'\n\\])')
    |(?P<q>^\s*\.?[A-Za-z_]\w*:)
    |(?P<k>(?<![\w.])\.[a-z][a-z_]*\d*\b(?!:)|:lo12:)
    |(?P<c>(?<![\w.])(?:[xwdsq]\d+|v\d+(?:\.\d*[bhsd])?|sp|[xw]zr|[a-z]+_el[01])\b)
    |(?P<p>(?<![\w.])(?:INSTRUCOES)(?![\w.]))
    |(?P<n>\#?(?<![\w$.])-?(?:0[xb][\dA-Fa-f_]+|\d+(?:\.\d+)?)\b)
    """.replace("INSTRUCOES", "|".join(INSTRUCOES_ARM.split())),
    re.VERBOSE | re.MULTILINE,
)

# As peças de um padrão de regex, cada uma com o seu papel: e símbolo especial ou classe, v quantas vezes, s um lugar, u grupo e alternativa,
# b condição ou opção, e l o próprio símbolo.
PECA_REGEX = re.compile(
    r"""
    (?P<b>\(\?<?[=!]|\(\?[aimsx]+\))
    |(?P<u>\(\?P<\w+>|\(\?<\w+>|\(\?P=\w+\)|\(\?\(\w+\)|\(\?(?:[aimsx]*:|>)|\(|\\[1-9]|\|)
    |(?P<f>\))
    |(?P<s>\\[bBAZz]|\^|\$)
    |(?P<e>\[\^?\]?(?:\\.|\[:\w+:\]|[^\]\\])*\]|\\p\{\w+\}|\\.|\.)
    |(?P<v>(?:[*+?]|\{\d+(?:,\d*)?\}|\{,\d+\})[?+]?)
    |(?P<l>.)
    """,
    re.VERBOSE | re.DOTALL,
)


def partes_do_padrao(padrao):
    """[(peça, papel)]. O parêntese que fecha tem o papel do que abriu."""
    saida, abertos = [], []
    for m in PECA_REGEX.finditer(padrao):
        papel = m.lastgroup
        if m[0][0] == "(" and m[0][-1] != ")" or m[0].startswith("(?("):
            abertos.append(papel)
        elif papel == "f":
            papel = abertos.pop() if abertos else "l"
        elif papel == "e" and m[0] in (r"\.", r"\(", r"\)", r"\?", r"\+", r"\*", r"\$", r"\[", r"\]", r"\|", r"\/", r"\#", r"\-", r"\^"):
            papel = "l"
        saida.append((m[0], papel))
    return saida


CAMPO_REGEX = re.compile(r"(padrão|texto|acha|guarda|troca por|vira)( +)(.*)")


def do_padrao(codigo):
    """Um bloco de padrão, texto e o que foi achado. O próprio Python procura, e o que ele acha ganha um fundo."""
    saida, padrao = [], ""
    for l in codigo.split("\n"):
        m = CAMPO_REGEX.fullmatch(l)
        if not m:
            raise ValueError(f"linha estranha em um exemplo de regex: {l}")
        nome, vao, valor = m.groups()
        if nome == "padrão":
            padrao = valor
            t = "".join(escape(p, quote=False) if q == "l" else f'<span class="x{q}">{escape(p, quote=False)}</span>' for p, q in partes_do_padrao(valor))
            t = f'<span class="xp">{t}</span>'
        elif nome == "texto":
            pecas = [{"\\n": "\n", "\\t": "\t"}.get(p, p) for p in re.findall(r"\\[nt]|[\s\S]", valor)]
            dentro = [False] * len(pecas)
            for a in re.finditer(padrao, "".join(pecas)):
                dentro[a.start() : a.end()] = [a.start() + 1] * (a.end() - a.start())
            t, antes = "", False
            for p, d in zip(pecas, dentro):
                t += ("</span>" if antes and antes != d else "") + ('<span class="xa">' if d and antes != d else "") + escape({"\n": "\\n", "\t": "\\t"}.get(p, p), quote=False)
                antes = d
            t += "</span>" if antes else ""
        else:
            t = f'<span class="{"xn" if valor == "nada" else "r" if nome != "troca por" else "t"}">{escape(valor, quote=False)}</span>'
        saida.append(f'<span class="xk">{nome}</span>{vao}{t}')
    return "\n".join(saida)


def do_terminal(codigo, sinais=("$ ",), linguagem="Bash"):
    """Os comandos depois de um cifrão, e o que eles mostram. Na apostila de Linux, depois de um # também: é o terminal do root."""
    return "\n".join(f'<span class="xk">{l[0]}</span> {colorir(l[2:], linguagem)}' if l.startswith(sinais) else f'<span class="r">{escape(l, quote=False)}</span>' for l in codigo.split("\n"))


PALAVRAS_RUBY = """alias and begin break case class def do else elsif end ensure extend false for if in include module next nil not or prepend
private raise redo refine require rescue retry return self super then true undef unless until using when while yield loop"""

# Um símbolo tem a cor de um tipo, e um nome com @, a de uma classe. O que está em #{ } fica com a cor do texto.
RUBY = re.compile(
    r"""
    (?P<t>"(?:\\.|\#\{(?:[^{}"]|"[^"]*"|\{[^{}]*\})*\}|[^"\\\n])*"|'(?:\\.|[^'\\\n])*'|%w\[[^\]]*\]|(?<=[(,])\s?/(?:\\.|[^/\\\n])+/)
    |(?P<r>\#.*)
    |(?P<k>(?<![:\w]):[A-Za-z_]\w*[?!]?|\b[A-Za-z_]\w*:(?!:)(?=[\s,)}]|$)|\b(?:attr_reader|attr_writer|attr_accessor)\b)
    |(?P<c>(?<!\w)@\w+|(?<!\w)\$\d|\b[A-Z]\w*)
    |(?P<p>(?<![.\w])(?:PALAVRAS)\b(?![?!:])|\bblock_given\?|->)
    |(?P<n>\b0x[\da-fA-F]+\b|\b\d[\d_]*(?:\.\d+)?\b)
    """.replace("PALAVRAS", "|".join(PALAVRAS_RUBY.split())),
    re.VERBOSE | re.MULTILINE,
)

PALAVRAS_ELIXIR = """after alias and case catch cond def defexception defimpl defmodule defp defprotocol defstruct do else end false fn for if import in nil not
or quote raise receive rescue require reraise true try unless use when with"""

# Um átomo tem a cor de um tipo, e um nome com maiúscula ou com @, a de uma classe. O que está em #{ } fica com a cor do texto.
ELIXIR = re.compile(
    r"""
    (?P<t>~[a-zA-Z](?:"(?:\\.|[^"\\\n])*"|/(?:\\.|[^/\\\n])+/)|"(?:\\.|\#\{(?:[^{}"]|"[^"]*"|\{[^{}]*\})*\}|[^"\\\n])*")
    |(?P<r>\#.*)
    |(?P<k>(?<![:\w]):[A-Za-z_]\w*[?!]?|\b[a-z_]\w*[?!]?:(?=\s|$))
    |(?P<c>(?<!\w)@\w+|\b__MODULE__\b|\b[A-Z]\w*)
    |(?P<p>(?<![.\w])(?:PALAVRAS)\b(?![?!:(]|\.)|(?<![.\w])(?:raise|not|fn|if|for|case)\b(?=\())
    |(?P<n>\b\d[\d_]*(?:\.\d+)?\b)
    """.replace("PALAVRAS", "|".join(PALAVRAS_ELIXIR.split())),
    re.VERBOSE | re.MULTILINE,
)

# Um arquivo de idioma: as chaves, os textos e os números.
PALAVRAS_ZIG = """addrspace align allowzero and anyframe asm break callconv catch comptime const continue defer else enum errdefer error export
extern false fn for if inline linksection noalias noinline nosuspend null opaque or orelse packed pub resume return struct suspend switch test
threadlocal true try undefined union unreachable var volatile while"""

# A classe é uma função embutida, como @intCast, ou um nome com maiúscula. Uma linha que começa com \\\\ é texto puro.
ZIG = re.compile(
    r"""
    (?P<r>//.*)
    |(?P<t>\\\\.*|@?"(?:\\.|[^"\\\n])*"|'(?:\\.|[^'\\\n])+')
    |(?P<c>@[A-Za-z]\w*|(?<![\w])[A-Z](?:\w*[a-z]\w*)?\b)
    |(?P<n>\b0[xbo][\da-fA-F_]+\b|\b\d[\d_]*(?:\.\d+)?\b)
    |(?P<k>(?<!\.)\b(?:[iu]\d+|[iu]size|f16|f32|f64|f80|f128|bool|void|type|anytype|anyerror|anyopaque|noreturn|comptime_int|comptime_float|c_int|c_uint|c_long)\b)
    |(?P<p>(?<!\.)\b(?:PALAVRAS)\b)
    """.replace("PALAVRAS", "|".join(PALAVRAS_ZIG.split())),
    re.VERBOSE | re.MULTILINE,
)

YAML = re.compile(r"""(?P<r>\#.*)|(?P<t>"(?:\\.|[^"\\\n])*")|(?P<k>[\w-]+:(?=\s|$))|(?P<n>\b\d+\b)""", re.MULTILINE)

LINGUAGENS = {"Rails": RUBY, "YAML": YAML, "Python": PYTHON, "Python avançado": PYTHON, "C#": CSHARP, "C# avançado": CSHARP, "Java": JAVA, "Java avançado": JAVA, "C++": CPP, "C++ avançado": CPP_AVANCADO, "Go": GO, "COBOL": COBOL, "Rust": RUST, "Rust avançado": RUST_AVANCADO, "C": C, "C avançado": C, "Makefile": BASH, "Bash": BASH, "SQL": SQL, "JavaScript": JAVASCRIPT, "TypeScript": TYPESCRIPT, "WAT": WAT, "CHIP-8": CHIP8, "Terminal": BASH, "PHP": PHP, "HTML": HTML, "CSS": CSS, "Kotlin": KOTLIN, "Git": GIT, "Assembly x64": ASM_X64, "Assembly ARM": ASM_ARM, "Regex": PYTHON, "Algoritmos": PYTHON, "Lua": LUA, "Ruby": RUBY, "Elixir": ELIXIR, "análise de dados": PYTHON, "Zig": ZIG, "redes neurais": PYTHON, "Linux": LINUX}


PEDACO_ERB = re.compile(r"<%[=#]?[\s\S]*?%>")


def lingua_do_lugar(lugar):
    """Na apostila de Rails, o nome do arquivo diz em que linguagem ele é."""
    if lugar.endswith(".erb") or lugar in ("uma página", "um formulário"):
        return "ERB"
    return {"js": "JavaScript", "yml": "YAML"}.get(lugar.rpartition(".")[2], "Rails")


def lingua(codigo, linguagem):
    """A linguagem de um bloco. As apostilas de WebAssembly e de PHP misturam várias, e o próprio código diz qual é: a página mostra o nome dela."""
    if linguagem == "PHP":  # uma apostila de PHP também mostra a página que sai, o JavaScript que a pede e o terminal
        if re.match(r"php -", codigo):
            return "Terminal"
        if re.search(r"\bawait \w", codigo):
            return "JavaScript"
        return "HTML" if re.match(r"\s*<[a-z!]", codigo) and "<?" not in codigo else "PHP"
    if linguagem == "HTML, CSS e JS":
        from paginas import lingua_da_web

        return lingua_da_web(codigo)
    if linguagem.startswith("Assembly"):  # a função em Assembly, o programa em C que a chama e os comandos que juntam os dois
        if codigo.startswith("#include"):
            return "C"
        return "Terminal" if re.match(r"(?:nasm|cat|qemu|aarch64|echo|ls)[\w-]* ", codigo) else linguagem
    if linguagem == "C avançado":  # o código, o Makefile e os comandos
        return "Terminal" if codigo.startswith("$ ") else "Makefile" if codigo.startswith("# Makefile") else linguagem
    if linguagem == "Rails":  # o console, o terminal e o HTML que sai de uma página
        return "Terminal" if codigo.startswith("$ ") else "HTML" if codigo.startswith("<") else linguagem
    if linguagem in ("Rust avançado", "Zig"):
        return "Terminal" if codigo.startswith("$ ") else linguagem
    if linguagem == "Regex":  # um padrão com textos ou Python, que não levam etiqueta, e os outros lugares em que se usa regex
        if codigo.startswith("$ "):
            return "Terminal"
        return "JavaScript" if re.search(r"^[^#]*  // ", codigo, re.MULTILINE) else "Regex"
    if linguagem != "WebAssembly":
        return linguagem
    if re.search(r";;|^\s*\((?:module|func|import|memory|global|data|table|elem|local|param)\b|^\s*\(?(?:i32|i64|f32|f64|local|global|memory)\.\w", codigo, re.MULTILINE):
        return "WAT"
    if re.match(r"[\dA-F]{3}: ", codigo):
        return "CHIP-8"
    if re.match(r"(?:rustc|rustup|wat2wasm|wasm-pack|python3|node|npm|cargo) ", codigo):
        return "Terminal"
    if re.search(r"\bfn \w|\blet mut\b|^static \w+: |^use \w|::|->|\bpub\b|\w!\(|&mut|(?:\b|_)[ui](?:8|16|32|64)\b|\b0[xb][\dA-F_]|^#\[|\.len\(\)|\bmatch \w", codigo, re.MULTILINE):
        return "Rust"
    return "JavaScript"


def _texto_do_bash(texto):
    """O interior de um texto que ainda passa pelas trocas, com o que é trocado em destaque."""
    saida, fim = "", 0
    for m in DENTRO_BASH.finditer(texto):
        if m[0][0] == "\\":
            continue
        dentro = f"$({colorir(m[0][2:-1], 'Bash')})" if m[0].startswith("$(") else f'<span class="c">{escape(m[0], quote=False)}</span>'
        saida += f'<span class="t">{escape(texto[fim : m.start()], quote=False)}</span>{dentro}'
        fim = m.end()
    return saida + f'<span class="t">{escape(texto[fim:], quote=False)}</span>'


def _texto_com_crases(texto, linguagem):
    """O interior de um texto entre crases, com o código de cada ${ } colorido como código."""
    saida, fim = "", 0
    for m in DENTRO_JS.finditer(texto):
        if m[0][0] == "\\":
            continue
        saida += f'<span class="t">{escape(texto[fim : m.start()], quote=False)}</span>${{{colorir(m[1], linguagem)}}}'
        fim = m.end()
    return saida + f'<span class="t">{escape(texto[fim:], quote=False)}</span>'


def _texto_com_nomes(texto, dentro, linguagem):
    """O interior de um texto de PHP ou de Kotlin, com as variáveis em destaque e o código de cada ${ } colorido como código."""
    saida, fim = "", 0
    for m in dentro.finditer(texto):
        if m[0][0] == "\\":
            continue
        saida += f'<span class="t">{escape(texto[fim : m.start()], quote=False)}</span>'
        saida += f"${{{colorir(m[1], linguagem)}}}" if linguagem == "Kotlin" and m[0].startswith("${") else f'<span class="c">{escape(m[0], quote=False)}</span>'
        fim = m.end()
    return saida + f'<span class="t">{escape(texto[fim:], quote=False)}</span>'


def _pagina(codigo):
    """Um arquivo de PHP com partes fora das marcas: ali é HTML."""
    saida, fim = "", 0
    for m in PEDACO_PHP.finditer(codigo):
        saida += colorir(codigo[fim : m.start()], "HTML") + colorir(m[0], "PHP", True)
        fim = m.end()
    return saida + colorir(codigo[fim:], "HTML")


def _erb(codigo):
    """Uma página do Rails: HTML, com Ruby dentro das marcas."""
    saida, fim = "", 0
    for m in PEDACO_ERB.finditer(codigo):
        abre = re.match(r"<%[=#]?", m[0])[0]
        dentro = f'<span class="r">{escape(m[0], quote=False)}</span>' if abre == "<%#" else f'<span class="p">{escape(abre)}</span>{colorir(m[0][len(abre):-2], "Ruby")}<span class="p">%&gt;</span>'
        saida += colorir(codigo[fim : m.start()], "HTML") + dentro
        fim = m.end()
    return saida + colorir(codigo[fim:], "HTML")


def colorir(codigo, linguagem, so_codigo=False):
    if linguagem == "ERB":
        return _erb(codigo)
    if linguagem == "PHP" and not so_codigo and re.search(r"<\?(?:php|=)", codigo):
        return _pagina(codigo)
    if linguagem == "Regex" and re.match("padrão ", codigo):
        return do_padrao(codigo)
    if linguagem == "Terminal" and codigo.startswith("$ "):
        return do_terminal(codigo)
    if linguagem == "Linux" and codigo.startswith("$ "):
        return do_terminal(codigo, ("$ ", "# "), linguagem)
    saida, fim = [], 0
    for m in LINGUAGENS[linguagem].finditer(codigo):
        aberto = linguagem == "Bash" and m.lastgroup == "t" and "$" in m[0] and m[0][0] not in "'\\" and codigo[m.start() - 2 : m.start()] != "'\n"
        if m[0][0] == "`" and linguagem in ("JavaScript", "TypeScript"):
            saida += [escape(codigo[fim : m.start()], quote=False), _texto_com_crases(m[0], linguagem)]
            fim = m.end()
            continue
        if m.lastgroup == "t" and "$" in m[0] and m[0][0] != "'" and not m[0].startswith("<<<'") and linguagem in ("PHP", "Kotlin"):
            saida += [escape(codigo[fim : m.start()], quote=False), _texto_com_nomes(m[0], DENTRO_PHP if linguagem == "PHP" else DENTRO_KT, linguagem)]
            fim = m.end()
            continue
        saida += [escape(codigo[fim : m.start()], quote=False), _texto_do_bash(m[0]) if aberto else f'<span class="{m.lastgroup}">{escape(m[0], quote=False)}</span>']
        fim = m.end()
    return "".join(saida) + escape(codigo[fim:], quote=False)
