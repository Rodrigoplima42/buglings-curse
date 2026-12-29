// Confere os exemplos de TypeScript da apostila, e compara com o que está escrito depois do //.
//
// Quem o chama é o conferir.py da raiz: conferir.py typescript [capítulos] [--erros]. Precisa do Node 26 e do TypeScript 7, que
// é procurado em typescript/conferir/node_modules e no curso, em ../*/typelings*/node_modules.
//
// Primeiro o tsc confere os tipos de todas as seções, com as mesmas regras do curso:
//     n.toUpperCase();        // não compila      o tsc recusa esta linha. Nenhuma outra pode ter erro
//     // Type 'string' is...                      logo abaixo dela, em inglês: é a mensagem
//     const t = f(1);         // tipo: number     o tipo é exatamente este. Serve também para um type e para uma conta solta
//     // tipo Nome: { x: 1 }                      a mesma coisa, para um nome já criado, em uma linha ou mais
// Depois os tipos são apagados e o programa roda, com a conferência da apostila de JavaScript: valores, tela e erros. As linhas
// que não compilam ficam de fora, menos as de dentro de uma função ou de um objeto.

import { spawnSync } from "node:child_process";
import { existsSync, globSync, mkdirSync, mkdtempSync, readdirSync, rmSync, symlinkSync, writeFileSync } from "node:fs";
import { stripTypeScriptTypes } from "node:module";
import { tmpdir } from "node:os";
import { dirname, join } from "node:path";
import { codigos, comparar, marcar, principal, rodar, separar } from "../../javascript/conferir/conferir.mjs";

const RAIZ = dirname(dirname(import.meta.dirname));
const modulos = [join(import.meta.dirname, "node_modules"), ...globSync(join(dirname(RAIZ), "*/typelings*/node_modules"))].find((p) => existsSync(join(p, "typescript")));
if (!modulos) {
  console.error("não achei o TypeScript: rode o typelings uma vez, ou npm install typescript @types/node em typescript/conferir");
  process.exit(2);
}

const RECUSA = /\s\/\/ não compila$/;
const TIPO = /^(.*?);?\s+\/\/ tipo: (.+)$/;
const DE_UM_NOME = /^\s*\/\/ tipo (\w+): (.*)$/;
const ARQUIVO = /^\/\/ ([\w.-]+\.ts)$/;
const MENSAGEM = /^\s*\/\/ ((?:Type|Property|Argument|Expected|Object|Cannot|Element|Parameter|Class|This|Variable|A |An |No |Not |Function|Generic|'\w+').*)$/;
const NOME = /^\s*(?:export )?(?:const|let|type|function|class|interface) (\w+)/;
const vazia = (l) => l.replace(/[^\n]/g, " ");

const REGRAS = {
  compilerOptions: {
    target: "es2024", lib: ["es2024"], module: "nodenext", types: ["node"], strict: true, noEmit: true, skipLibCheck: true,
    moduleDetection: "force", verbatimModuleSyntax: true, erasableSyntaxOnly: true, allowImportingTsExtensions: true,
  },
  include: ["**/*.ts"],
};
const APOIO = `type Iguais<A, B> = (<T>() => T extends A ? 1 : 2) extends <T>() => T extends B ? 1 : 2 ? true : false;
declare global { function __mesmo<A, B>(_: Iguais<A, B>): void; }
export {};
`;

/** Prepara uma seção para o tsc: acrescenta às linhas a conferência dos tipos escritos, sem mudar o número de nenhuma. */
function preparar(linhas) {
  const recusadas = new Map(), afirmados = new Map(), limpas = [...linhas];
  const novas = [...linhas];
  for (let i = 0; i < linhas.length; i++) {
    const l = linhas[i];
    if (RECUSA.test(l)) {
      const onde = i;
      let mensagem = "";
      while (MENSAGEM.test(linhas[i + 1] ?? "") || (mensagem && /^\s*\/\/ {3}/.test(linhas[i + 1] ?? ""))) {
        i++;
        mensagem += (mensagem ? " " : "") + linhas[i].trim().slice(3).trim();
        limpas[i] = "";
      }
      const dentro = /^\s|^[)\]}]/.test(l);
      recusadas.set(onde, mensagem);
      limpas[onde] = dentro ? l.replace(RECUSA, "") : vazia(l);
      // Uma função ou classe recusada na primeira linha sai inteira.
      if (!dentro && /[{(\[]\s*$/.test(l.replace(RECUSA, ""))) {
        do limpas[++i] = "";
        while (!/^[)\]}]/.test(linhas[i]) && i + 1 < linhas.length);
      }
      continue;
    }
    const nome = l.match(DE_UM_NOME);
    if (nome) {
      let tipo = nome[2], ate = i;
      while (/^\s*\/\/ {2,}|^\s*\/\/ [}|)\]]/.test(linhas[ate + 1] ?? "")) tipo += " " + linhas[++ate].trim().slice(2).trim();
      const eTipo = linhas.slice(0, i).some((x) => new RegExp(`^\\s*(?:export )?(?:type|interface|class) ${nome[1]}\\b`).test(x));
      novas[i] = `__mesmo<${eTipo ? "" : "typeof "}${nome[1]}, ${tipo}>(true);`;
      afirmados.set(i, `${nome[1]}: ${tipo}`);
      for (let k = i; k <= ate; k++) limpas[k] = "";
      for (let k = i + 1; k <= ate; k++) novas[k] = "";
      i = ate;
      continue;
    }
    const tipo = l.match(TIPO);
    if (tipo) {
      const [, codigo, t] = tipo;
      const criado = codigo.match(NOME);
      if (/^\s*type /.test(codigo)) novas[i] = `${codigo}; __mesmo<${criado[1]}, ${t}>(true);`;
      else if (criado) novas[i] = `${codigo}; __mesmo<typeof ${criado[1]}, ${t}>(true);`;
      else novas[i] = `{ const __x = (${codigo}); __mesmo<typeof __x, ${t}>(true); }`;
      afirmados.set(i, `${codigo.trim()}: ${t}`);
      limpas[i] = criado ? codigo + ";" : "";
    }
  }
  return { novas, limpas, recusadas, afirmados };
}

const pasta = mkdtempSync(join(tmpdir(), "tipos-"));
writeFileSync(join(pasta, "package.json"), '{ "type": "module" }');
writeFileSync(join(pasta, "tsconfig.json"), JSON.stringify(REGRAS));
writeFileSync(join(pasta, "apoio.ts"), APOIO);
symlinkSync(modulos, join(pasta, "node_modules"));

// Todas as seções de uma vez, porque começar o tsc custa mais que conferir.
const [capitulos, ...resto] = process.argv.slice(2);
const so = resto.filter((a) => a !== "--erros");
const prontas = new Map();
for (const arquivo of readdirSync(capitulos).filter((a) => a.endsWith(".md")).sort()) {
  if (so.length && !so.includes(arquivo.slice(0, 2))) continue;
  for (const [secao, bloco] of codigos(join(capitulos, arquivo))) {
    const s = prontas.get(secao) ?? prontas.set(secao, { linhas: [], fins: [], arquivos: {} }).get(secao);
    const nome = bloco[0].match(ARQUIVO);
    if (nome) {
      s.arquivos[nome[1]] = bloco.slice(1).join("\n") + "\n";
      continue;
    }
    s.fins.push([s.linhas.length + 1, s.linhas.length + bloco.length]);
    s.linhas.push(...separar(bloco), "");
  }
}
for (const [secao, s] of prontas) {
  s.pasta = `s${secao.replace("+", "x")}`;
  mkdirSync(join(pasta, s.pasta));
  Object.assign(s, preparar(s.linhas));
  for (const [nome, texto] of Object.entries(s.arquivos)) writeFileSync(join(pasta, s.pasta, nome), texto);
  writeFileSync(join(pasta, s.pasta, "secao.ts"), s.novas.join("\n") + "\nexport {};\n");
}
const { stdout } = spawnSync(process.execPath, [join(modulos, "typescript/lib/tsc.js"), "--pretty", "false"], { cwd: pasta, encoding: "utf8", maxBuffer: 1e8 });
const erros = new Map();
let ultimo = null;
for (const l of stdout.split("\n")) {
  const [, onde, arquivo, linha, codigo, mensagem] = l.match(/^(s\w+)\/([\w.-]+)\((\d+),\d+\): error (TS\d+): (.*)$/) ?? [];
  if (onde) {
    ultimo = { arquivo, linha: Number(linha) - 1, codigo, mensagem, resto: "" };
    erros.set(onde, [...(erros.get(onde) ?? []), ultimo]);
  } else if (ultimo && l.trim()) ultimo.resto += `\n      ${l.trimEnd()}`;
}

const igual = (escrita, obtida) => {
  const limpa = (t) => t.replace(/\.$/, "").trim();
  return escrita.endsWith("...") ? obtida.startsWith(escrita.slice(0, -3).trimEnd()) : limpa(escrita) === limpa(obtida);
};

async function conferir(temporaria, blocos, secao) {
  const r = { certos: 0, problemas: [], comuns: [], recados: [] };
  const s = [...prontas.values()].find((x) => temporaria.endsWith("/" + x.pasta.slice(1)));
  const vistos = new Set();
  for (const e of erros.get(s.pasta) ?? []) {
    const linha = s.linhas[e.linha] ?? "";
    if (e.arquivo === "secao.ts" && s.recusadas.has(e.linha)) {
      if (vistos.has(e.linha)) continue;
      vistos.add(e.linha);
      const escrita = s.recusadas.get(e.linha);
      const inteira = [e.mensagem, ...e.resto.split("\n").map((l) => l.trim()).filter(Boolean)];
      if (escrita && !inteira.some((m) => igual(escrita, m))) r.problemas.push(`${linha}\n      escrito: ${escrita}\n      obtido:  ${inteira.join("\n               ")}`);
      else r.certos += escrita ? 2 : 1;
      r.recados.push(`${linha.trim()}\n      ${e.mensagem}${e.resto}`);
    } else if (e.arquivo === "secao.ts" && s.afirmados.has(e.linha)) {
      r.problemas.push(`o tipo não é o escrito: ${s.afirmados.get(e.linha)}\n      ${e.mensagem}`);
      s.afirmados.delete(e.linha);
    } else r.problemas.push(`não compila, sem estar escrito: ${e.arquivo}: ${linha}\n      ${e.codigo} ${e.mensagem}${e.resto}`);
  }
  for (const n of s.recusadas.keys()) if (!vistos.has(n)) r.problemas.push(`compila, e estava escrito que não: ${s.linhas[n]}`);
  r.certos += s.afirmados.size;

  let codigo;
  try {
    codigo = stripTypeScriptTypes(separar(s.limpas).join("\n")).replace(/[ \t]+$/gm, "");
  } catch (e) {
    r.problemas.push(`o Node não apaga os tipos: ${e.message.split("\n")[0]}`);
    return r;
  }
  mkdirSync(temporaria);
  writeFileSync(join(temporaria, "package.json"), '{ "type": "module" }');
  for (const [nome, texto] of Object.entries(s.arquivos)) writeFileSync(join(temporaria, nome), texto);
  let marcado, esperados;
  try {
    [marcado, esperados] = marcar(codigo, r, s.fins);
  } catch (e) {
    r.problemas.push(`o que sobra sem os tipos tem um erro de escrita: ${e.message}\n${codigo}`);
    return r;
  }
  if (esperados.length) comparar(esperados, await rodar(temporaria, marcado, esperados), r);
  return r;
}

await principal(conferir);
rmSync(pasta, { recursive: true });
