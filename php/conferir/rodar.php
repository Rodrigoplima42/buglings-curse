<?php
// Roda os comandos de um bloco, um por um, e compara cada um com a nota dele. Quem o chama é o conferir.py desta pasta.

final class Conferencia
{
    public static int $certos = 0;
    public static array $problemas = [];
    public static array $soltos = [];
    public static array $avisos = [];
    public static string $tela = "";
    public static ?int $agora = null;
    public static string $volta = "";

    /** O que o valor é, escrito como em um programa. */
    public static function mostra(mixed $v): string
    {
        if (is_array($v)) {
            $partes = [];
            foreach ($v as $k => $x) {
                $partes[] = (array_is_list($v) ? "" : self::mostra($k) . " => ") . self::mostra($x);
            }
            return "[" . implode(", ", $partes) . "]";
        }
        return match (true) {
            $v === null => "null",
            is_bool($v) => $v ? "true" : "false",
            is_string($v) => json_encode($v, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES),
            is_float($v) => var_export($v, true),
            $v instanceof UnitEnum => $v::class . "::" . $v->name,
            is_object($v) => "um objeto " . $v::class,
            default => (string) $v,
        };
    }

    /** [entendeu?, valor] do que está escrito em uma nota. Só entende valores: nada de chamar funções. */
    public static function le(string $t): array
    {
        try {
            $simbolos = @PhpToken::tokenize("<?php return $t;", TOKEN_PARSE);
        } catch (Throwable) {
            return [false, null];
        }
        foreach ($simbolos as $i => $s) {
            if ($s->is([T_OPEN_TAG, T_RETURN, T_WHITESPACE, T_LNUMBER, T_DNUMBER, T_CONSTANT_ENCAPSED_STRING, T_DOUBLE_ARROW, T_DOUBLE_COLON, "[", "]", ",", "-", ";"])) {
                continue;
            }
            $enum = $simbolos[$i + 1]->is(T_DOUBLE_COLON) || $simbolos[$i - 1]->is(T_DOUBLE_COLON);
            if (!$s->is([T_STRING, T_NAME_QUALIFIED]) || !($enum || in_array($s->text, ["true", "false", "null", "INF", "PHP_INT_MAX", "PHP_INT_MIN"], true))) {
                return [false, null];
            }
        }
        try {
            return [true, eval("return $t;")];
        } catch (Throwable) {
            return [false, null];
        }
    }

    /** true, false ou null, quando a nota não é um valor. Depois do valor pode vir uma explicação. */
    public static function bate(mixed $valor, string $nota): ?bool
    {
        $cortes = [strlen($nota)];
        foreach ([", ", ": ", " ("] as $s) {
            for ($p = strpos($nota, $s); $p !== false; $p = strpos($nota, $s, $p + 1)) {
                $cortes[] = $p;
            }
        }
        rsort($cortes);
        foreach ($cortes as $c) {
            [$entendeu, $lido] = self::le(substr($nota, 0, $c));
            if ($entendeu) {
                return is_float($lido) && is_nan($lido) ? is_nan($valor) : $lido === $valor;
            }
        }
        if (str_starts_with($nota, "NAN")) {
            return is_float($valor) && is_nan($valor);
        }
        if (preg_match('/^um objeto (\w+)/', $nota, $m)) {
            return is_object($valor) && (new ReflectionClass($valor))->getShortName() === $m[1];
        }
        return null;
    }

    /** O valor de uma expressão com as variáveis do exemplo, e só elas. */
    private static function calcula(string $__expressao, array $__vars): mixed
    {
        extract($__vars, EXTR_SKIP);
        return eval("return $__expressao;");
    }

    public static function fecha(?array $fatal): void
    {
        file_put_contents(self::$volta, json_encode(["certos" => self::$certos, "problemas" => self::$problemas, "soltos" => self::$soltos, "fatal" => $fatal], JSON_INVALID_UTF8_SUBSTITUTE));
    }

    public static function nota(array $p, ?Throwable $erro, mixed $valor, string $saida, array $vars): void
    {
        $nota = $p["nota"];
        $falha = fn(string $obtido) => self::$problemas[] = "{$p['codigo']}\n      escrito: $nota\n      obtido:  $obtido";
        if ($erro) {
            $nome = (new ReflectionClass($erro))->getShortName();
            $dito = preg_match('/^' . $nome . '\b(?:: (.*))?/', $nota, $m) && (!isset($m[1]) || str_contains($erro->getMessage(), rtrim($m[1], ".")));
            $dito ? self::$certos++ : $falha("$nome: {$erro->getMessage()}");
            self::$tela .= $saida;
            return;
        }
        if (self::$avisos) {
            $dito = preg_match('/\baviso\b(?:: (.*))?/', $nota, $m) && (!isset($m[1]) || str_contains(implode("\n", self::$avisos), rtrim($m[1], ".")));
            if (!$dito) {
                $falha("aviso: " . implode(" / ", self::$avisos));
                return;
            }
            self::$certos++;
            if (str_starts_with($nota, "aviso") || str_starts_with($nota, "um aviso")) {
                self::$tela .= $saida;
                return;
            }
            $nota = preg_replace('/,? (?:com|e) (?:o|um) aviso.*$/', "", $nota);
        } elseif (preg_match('/\baviso: /', $nota)) {
            $falha("nenhum aviso");
            return;
        }
        if ($nota === "") {
            self::$tela .= $saida;
            return;
        }
        if (preg_match('/^(?:Parse|Fatal) error/', $nota) || preg_match('/^[A-Z]\w+(?:Error|Exception)\b/', $nota)) {
            $falha("nenhum erro" . ($p["expressao"] ? ", e o valor " . self::mostra($valor) : ""));
            return;
        }
        if (preg_match_all('/(\$\w+(?:->\w+)*) é (.+?)(?=(?:,| e) \$|$)/u', $nota, $pares, PREG_SET_ORDER)) {
            foreach ($pares as [, $var, $escrito]) {
                $tem = self::calcula($var, $vars);
                $r = self::bate($tem, $escrito);
                $r ? self::$certos++ : $falha("$var é " . self::mostra($tem));
            }
            self::$tela .= $saida;
            return;
        }
        if ($saida !== "") {
            rtrim($saida, "\n") === $nota ? self::$certos++ : $falha(json_encode($saida, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES));
            return;
        }
        if (!$p["expressao"]) {
            if (!preg_match('/^(\$\w+(?:->\w+|\[[^\]]*\])*)\s*(?:(?:[-+*\/.%]|\*\*|\?\?)?=(?!=)|\+\+;|--;)/', $p["codigo"], $m)) {
                self::$soltos[] = $nota;
                return;
            }
            $valor = self::calcula($m[1], $vars);
        }
        $r = self::bate($valor, $nota);
        if ($r === null && !$p["expressao"]) {
            self::$soltos[] = $nota;
        } elseif ($r) {
            self::$certos++;
        } else {
            $falha(self::mostra($valor));
        }
    }

    public static function inteira(array $linhas): void
    {
        if (!$linhas) {
            return;
        }
        if (self::$tela === "") {
            array_push(self::$soltos, ...$linhas);
            return;
        }
        $saiu = array_map(rtrim(...), explode("\n", rtrim(self::$tela, "\n")));
        if ($saiu === array_map(rtrim(...), $linhas)) {
            self::$certos += count($linhas);
        } else {
            self::$problemas[] = "saída do bloco\n      escrito: " . implode("\n               ", $linhas) . "\n      obtido:  " . implode("\n               ", $saiu);
        }
        self::$tela = "";
    }
}

Conferencia::$volta = $argv[2];
error_reporting(E_ALL);
set_error_handler(function (int $tipo, string $mensagem): bool {
    if (error_reporting() & $tipo) {
        Conferencia::$avisos[] = $mensagem;
    }
    return true;
});
register_shutdown_function(function (): void {
    $e = error_get_last();
    if (Conferencia::$agora !== null) {
        while (ob_get_level()) {
            ob_end_clean();
        }
        Conferencia::fecha([Conferencia::$agora, $e["message"] ?? "o programa acabou no meio"]);
    }
});

$__pecas = json_decode(file_get_contents($argv[1]), true);
unset($argv, $argc);
foreach ($__pecas as $__i => $__p) {
    $__erro = $__valor = null;
    $__saida = "";
    Conferencia::$avisos = [];
    if (!$__p["pula"]) {
        Conferencia::$agora = $__i;
        ob_start();
        try {
            $__valor = eval($__p["antes"] . ($__p["expressao"] ? "return {$__p['codigo']};" : $__p["codigo"]));
        } catch (ParseError $__erro) {
            ob_end_clean();
            Conferencia::fecha([$__i, "Parse error: " . $__erro->getMessage()]);
            Conferencia::$agora = null;
            exit;
        } catch (Throwable $__erro) {
        }
        $__saida = ob_get_clean();
        Conferencia::$agora = null;
        if ($__p["vale"]) {
            Conferencia::nota($__p, $__erro, $__valor, $__saida, get_defined_vars());
        }
    }
    if ($__p["vale"]) {
        Conferencia::inteira($__p["depois"]);
    }
}
if (trim(Conferencia::$tela) !== "") {
    Conferencia::$soltos[] = "[saiu sem nota] " . json_encode(Conferencia::$tela, JSON_UNESCAPED_UNICODE);
}
Conferencia::fecha(null);
