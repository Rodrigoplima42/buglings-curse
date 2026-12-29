"""Roda os exemplos da apostila de POO, cada um com o conferidor da apostila da sua linguagem.

Quem o chama é o conferir.py da raiz: conferir.py poo [linguagens] [capítulos] [--erros], por exemplo: conferir.py poo java cpp 05.
Precisa do que as apostilas de Java, C#, Python, PHP e C++ precisam.

A linha [java], [csharp], [python], [php] ou [cpp] diz de quem são os blocos seguintes, até a próxima linha dessas ou a próxima seção.
Os blocos de cada linguagem vão para uma pasta de capítulos só dela, e o que o conferidor aceita está no começo de cada um.
Aqui, um texto do Python também leva aspas duplas, como nas outras quatro.
"""

import ast
import re
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
CHAMADAS = {
    "java": (["java", "-XX:TieredStopAtLevel=1", RAIZ / "java/conferir/Conferir.java"], RAIZ),
    "csharp": (["dotnet", "run", "conferir.cs", "--"], RAIZ / "csharp/conferir"),
    "python": ([sys.executable, "-B", RAIZ / "conferir.py"], RAIZ),
    "php": ([sys.executable, "-B", RAIZ / "php/conferir/conferir.py"], RAIZ),
    "cpp": ([sys.executable, "-B", RAIZ / "cpp/conferir/conferir.py"], RAIZ),
}


def separar(texto):
    """{linguagem: o capítulo só com ela}."""
    saida, atual = {l: [] for l in CHAMADAS}, None
    for trecho in re.split(r"\n\s*\n", texto.strip("\n")):
        marca = re.fullmatch(r"\[(\w+)\]", trecho)
        if marca:
            atual = marca[1]
        elif trecho.startswith("#"):
            atual = None
            for partes in saida.values():
                partes.append(trecho)
        elif atual:
            saida[atual].append(trecho)
    return {l: "\n\n".join(p) + "\n" for l, p in saida.items()}


def aspas(texto):
    """O conferidor de Python compara com o repr, que usa aspas simples."""
    return re.sub(r'(?m)^(    .*  # )(".*")$', lambda m: m[1] + repr(ast.literal_eval(m[2])), texto)


FECHADO = re.compile(r"(?m)^    (new (\w+)\(.*?\)) +// não compila\n?")


def construtores_fechados(texto):
    """[(linha, problema ou "")] de cada "new X()" que o Java deve recusar porque o construtor de X é private.

    Com as duas classes no mesmo arquivo ele aceitaria, e por isso aqui cada uma fica no seu."""
    saida = []
    for secao in texto.split("\n## "):
        for criar, classe in FECHADO.findall(secao):
            corpo = re.search(rf"(?ms)^    class {classe} \{{.*?^    \}}", secao)
            if not corpo or f"private {classe}(" not in corpo[0]:
                continue
            with tempfile.TemporaryDirectory() as t:
                (Path(t) / f"{classe}.java").write_text(corpo[0], encoding="utf-8")
                (Path(t) / "Prova.java").write_text(f"class Prova {{ Object p() {{ return {criar}; }} }}", encoding="utf-8")
                r = subprocess.run(["javac", "-J-Duser.language=en", "-d", t, "Prova.java", f"{classe}.java"], cwd=t, capture_output=True, text=True)
            saida.append((criar, "" if "has private access" in r.stderr and "1 error" in r.stderr else r.stderr or "compila"))
    return saida


def classes_do_java(texto):
    """O conferidor de Java põe tudo dentro de uma classe só. Uma classe de lá de dentro precisa de static para se criar sozinha, como faria
    no próprio arquivo, e uma classe recusada precisa estar dentro de outra."""
    for criar, _ in construtores_fechados(texto):
        texto = re.sub(rf"(?m)^    {re.escape(criar)} +// não compila\n?", "", texto)
    texto = re.sub(r"(?m)^    (class .*// não compila)$", r"    static class Recusa {\n        \1\n    }", texto)
    return re.sub(r"(?m)^    ((?:abstract |final )?class )", r"    static \1", texto)


ACERTOS = {"python": aspas, "java": classes_do_java}


def rodar(lingua, pasta, extras):
    comando, onde = CHAMADAS[lingua]
    alvo = pasta / lingua if lingua == "python" else pasta / lingua / "capitulos"
    r = subprocess.run([*comando, alvo, *extras], cwd=onde, capture_output=True, text=True, stdin=subprocess.DEVNULL)
    return r.returncode, (r.stdout + r.stderr).strip()


def main():
    origem, *args = sys.argv[1:]
    linguas = [a for a in args if a in CHAMADAS] or list(CHAMADAS)
    capitulos = {int(a) for a in args if a.isdigit()}
    extras = [a for a in args if a.startswith("--")]
    with tempfile.TemporaryDirectory() as t:
        pasta = Path(t)
        for arquivo in sorted(Path(origem).glob("*.md")):
            if capitulos and int(arquivo.name[:2]) not in capitulos:
                continue
            for lingua, texto in separar(arquivo.read_text(encoding="utf-8")).items():
                destino = pasta / lingua / "capitulos" / arquivo.name
                destino.parent.mkdir(parents=True, exist_ok=True)
                destino.write_text(ACERTOS.get(lingua, str)(texto), encoding="utf-8")
        ruins = 0
        if "java" in linguas:
            for arquivo in sorted(Path(origem).glob("*.md")):
                for criar, problema in construtores_fechados(separar(arquivo.read_text(encoding="utf-8"))["java"]):
                    ruins += bool(problema)
                    print(f"java, com um arquivo por classe: {criar} {problema or 'é recusado, como diz o texto'}\n")
        with ThreadPoolExecutor(2) as grupo:  # duas de cada vez: os compiladores já usam vários núcleos
            for lingua, (codigo, saida) in zip(linguas, grupo.map(lambda l: rodar(l, pasta, extras), linguas)):
                ruins += codigo != 0
                print(f"== {lingua}\n{saida}\n")
    return 1 if ruins else 0


if __name__ == "__main__":
    sys.exit(main())
