// Roda os exemplos de JavaScript da apostila, e compara com o resultado escrito depois do //.
//
// Quem o chama é o conferir.py da raiz: conferir.py javascript [capítulos] [--erros]. Precisa do Node 26, no Linux.
//
// Confere, comando por comando:
//     2 + 3                  // 5                 o valor da linha
//     console.log("oi");     // oi                o que apareceu na tela
//     nada                   // ReferenceError    o erro que ela lança, com ou sem a mensagem depois de dois pontos
//     const x;               // SyntaxError       o que o Node nem começa a rodar
//     Date.now()             // 1789, por exemplo um valor que muda a cada vez: confere só a forma
// e a saída inteira, quando ela vem em comentários no fim do bloco. Um comentário logo abaixo de um comando também é o
// resultado dele. Mostrar algo que não está escrito é um problema. Os outros comentários aparecem no fim.
//
// Cada seção é um módulo só, em uma pasta vazia. Um bloco que começa com o nome de um arquivo, como "// contas.js", vira
// esse arquivo.

import { spawn } from "node:child_process";
import { mkdirSync, mkdtempSync, readdirSync, readFileSync, rmSync, writeFileSync } from "node:fs";
import { createRequire } from "node:module";
import { tmpdir } from "node:os";
import { basename, join } from "node:path";
import vm from "node:vm";

const acorn = createRequire(import.meta.url)("internal/deps/acorn/acorn/dist/acorn");
const ERRO = /^(?:[A-Z]\w*Error|Error|Erro[A-Z]\w*)(?::|$)/;
const ARQUIVO = /^\/\/ ([\w.-]+\.(?:m?js|json|txt))$/;
const NOTA = /\s\/\/ (.*)$/;

/** Os blocos de código de um capítulo: [seção, linhas]. */
export function codigos(arquivo) {
  const achados = [];
  let secao = "", bloco = [];
  for (const linha of [...readFileSync(arquivo, "utf8").split("\n"), "fim"]) {
    if (linha.startsWith("    ") || (!linha.trim() && bloco.length)) {
      bloco.push(linha.slice(4));
      continue;
    }
    while (bloco.length && !bloco.at(-1).trim()) bloco.pop();
    if (bloco.length) achados.push([secao, bloco]);
    bloco = [];
    if (linha.startsWith("## ")) secao = linha.split(" ")[1];
  }
  return achados;
}

export function ler(codigo, onComment) {
  return acorn.parse(codigo, { ecmaVersion: "latest", sourceType: "module", locations: true, onComment });
}

const vale = (linhas) => {
  try {
    ler(linhas.join("\n"));
    return true;
  } catch {
    return false;
  }
};

/** Na apostila, uma linha solta não leva ponto e vírgula. Se a de baixo começa com ( [ ou crase, o JavaScript emendaria as duas. */
export function separar(linhas) {
  return linhas.map((l, i) => {
    const [, codigo, nota = ""] = l.match(/^(.*?)(\s+\/\/ .*)?$/);
    const resto = linhas.slice(i + 1);
    const n = resto.findIndex((x) => x.trim() && !x.trim().startsWith("//"));
    const junto = n >= 0 && (!/^\s*[(\[`]/.test(resto[n]) || (!nota && n === 0));
    return junto || !codigo.trim() || codigo.trim().startsWith("//") || /[,;({\[=+\-*/&|?:>]$/.test(codigo) ? l : `${codigo};${nota}`;
  });
}

/** A mensagem do Node para um módulo que ele se recusa a começar, ou "" se ele aceita. */
function recusa(codigo) {
  try {
    new vm.SourceTextModule(codigo);
    return "";
  } catch (e) {
    return `${e.name}: ${e.message}`;
  }
}

/** Tira de um bloco os trechos marcados com SyntaxError. O que vem antes deles tem de estar certo, e eles, errados. */
function semErrosDeEscrita(linhas, antes, r) {
  linhas = [...linhas];
  for (let i = 0; i < linhas.length; i++) {
    const nota = linhas[i].match(/\s\/\/ (SyntaxError.*)$/);
    if (!nota) continue;
    let de = i, ate = i;
    while (de > 0 && !vale(linhas.slice(0, de))) de--;
    while (ate + 1 < linhas.length && !vale(linhas.slice(ate + 1).filter((l) => !/\s\/\/ SyntaxError/.test(l)))) ate++;
    const trecho = linhas.slice(de, ate + 1).join("\n");
    if (vale([...antes, ...linhas.slice(0, de), trecho])) continue; // está bem escrito: é um erro que só aparece ao rodar, como o do JSON.parse
    const motivo = recusa([...antes, ...linhas.slice(0, de), trecho].join("\n"));
    if (motivo.startsWith(nota[1]) || bate(nota[1], motivo)) r.certos++;
    else r.problemas.push(`${trecho}\n      escrito: ${nota[1]}\n      obtido:  ${motivo || "o Node aceita"}`);
    r.recados.push(`${trecho.trim()}\n      ${motivo}`);
    linhas.fill("", de, ate + 1);
  }
  return linhas;
}

/** Marca cada comando de um módulo, para saber o que ele vale, mostra e lança. Devolve o código novo e o que se espera de cada um. */
export function marcar(codigo, r, fins) {
  const notas = [];
  const arvore = ler(codigo, notas);
  const linhas = codigo.split("\n");
  const sozinha = (n) => !linhas[n.loc.start.line - 1].slice(0, n.loc.start.column).trim();
  const esperados = [];
  const cortes = [];
  const usadas = new Set();
  const nos = arvore.body;
  nos.forEach((no, k) => {
    const espera = { codigo: codigo.slice(no.start, no.end), nota: null, abaixo: null, dentro: [], fim: null };
    const proximo = nos[k + 1]?.start ?? codigo.length;
    for (const n of notas) {
      const texto = n.value.replace(/^ /, "").trimEnd();
      if (n.start > no.start && n.end <= no.end) {
        if (n.type === "Line" && /console\./.test(linhas[n.loc.start.line - 1].slice(0, n.loc.start.column))) {
          espera.dentro.push(texto);
          usadas.add(n);
        }
      } else if (n.type === "Line" && n.start >= no.end && n.start < proximo) {
        if (n.loc.start.line === no.loc.end.line) {
          espera.nota = texto;
          usadas.add(n);
        } else if (sozinha(n)) {
          const anterior = notas[notas.indexOf(n) - 1];
          const segue = anterior && usadas.has(anterior) && anterior.loc.start.line === n.loc.start.line - 1 && sozinha(anterior);
          if (espera.nota === null && !espera.fim && n.loc.start.line === no.loc.end.line + 1) espera.abaixo = [texto];
          else if (segue && espera.fim) espera.fim.push(texto);
          else if (segue && espera.abaixo) espera.abaixo.push(texto);
          else if (fins.some(([de, ate]) => n.loc.start.line >= de && n.loc.start.line <= ate)) espera.fim = [texto];
          else continue;
          usadas.add(n);
        }
      }
    }
    // O último comando de um bloco termina a contagem do que apareceu nele.
    espera.ultimo = fins.some(([, ate]) => no.loc.end.line <= ate && (!nos[k + 1] || nos[k + 1].loc.start.line > ate));
    esperados.push(espera);
    const lanca = espera.nota !== null && ERRO.test(espera.nota);
    let novo = espera.codigo;
    if (no.type === "ExpressionStatement") novo = `try { __valor(${k}, (${codigo.slice(no.expression.start, no.expression.end)})); } catch (e) { __erro(${k}, e); }`;
    else if (lanca || /^(If|For|While|DoWhile|Try|Block|Switch|Throw|Labeled)/.test(no.type)) novo = `try { ${espera.codigo} } catch (e) { __erro(${k}, e); }`;
    const espere = espera.fim ? ` await __espere(${espera.fim.length});` : "";
    if (!/^(Import|Export)/.test(no.type)) novo = `__comeca(${k}); ${novo}${espere}`;
    cortes.push([no.start, no.end, novo]);
  });
  let saida = "", onde = 0;
  for (const [de, ate, novo] of cortes) {
    saida += codigo.slice(onde, de) + novo;
    onde = ate;
  }
  r.comuns.push(...notas.filter((n) => !usadas.has(n)).map((n) => n.value.trim()));
  return [saida + codigo.slice(onde), esperados];
}

// O que vai dentro do programa de cada seção: guarda o que cada comando fez e grava tudo no fim.
const APOIO = `
import { writeFileSync } from "node:fs";
import { Writable } from "node:stream";
import { inspect, isDeepStrictEqual } from "node:util";
const fatos = {}, soltos = [];
let atual = -1, total = 0;
const fato = (k) => (fatos[k] ??= { tela: [] });
const escreva = (t) => { const l = String(t).replace(/\\n$/, "").split("\\n"); fato(atual).tela.push(...l); total += l.length; };
globalThis.console = new console.Console(new Writable({ write(t, _, pronto) { escreva(t); pronto(); } }));
const vistos = { n: 0 };
globalThis.__comeca = (k) => { atual = k; };
globalThis.__espere = async (n) => { const alvo = vistos.n + n; for (let i = 0; i < 100 && total < alvo; i++) await new Promise((p) => setTimeout(p, 10)); await new Promise((p) => setTimeout(p, 15)); vistos.n = total; };
const ESPERADO = JSON.parse(process.env.ESPERADO);
globalThis.__valor = (k, v) => {
  const f = fato(k), nota = ESPERADO[k];
  f.valor = inspect(v, { depth: 9, breakLength: Infinity });
  f.nada = v === undefined;
  if (nota === null) return;
  try { f.igual = isDeepStrictEqual(v, new Function("return (" + nota + "\\n)")()); } catch { f.igual = false; }
};
globalThis.__erro = (k, e) => { fato(k).erro = e instanceof Error ? (e.name === "Error" ? e.constructor.name : e.name) + ": " + e.message : "lançou " + inspect(e); };
process.on("unhandledRejection", (e) => soltos.push(String(e)));
process.on("uncaughtException", (e) => soltos.push(String(e)));
process.on("exit", () => writeFileSync(process.env.FATOS, JSON.stringify({ fatos, soltos })));
`;

const EXEMPLO = ", por exemplo";
const forma = (t) => t.replace(/\d+/g, "9");
const aspas = (t) => t.replaceAll("'", '"');

function bate(escrito, obtido) {
  if (escrito.endsWith(EXEMPLO)) return forma(escrito.slice(0, -EXEMPLO.length)) === forma(aspas(obtido)) || forma(escrito.slice(0, -EXEMPLO.length)) === forma(obtido);
  if (escrito.endsWith("...")) return obtido.startsWith(escrito.slice(0, -3)) || aspas(obtido).startsWith(escrito.slice(0, -3));
  return escrito.trimEnd() === obtido.trimEnd();
}

/** Compara o que cada comando fez com o que está escrito. */
export function comparar(esperados, { fatos, soltos }, r) {
  const mal = (e, escrito, obtido) => r.problemas.push(`${e.codigo}\n      escrito: ${escrito}\n      obtido:  ${obtido}`);
  let pendente = [];
  esperados.forEach((e, k) => {
    const f = fatos[k] ?? { tela: [] };
    const nota = e.nota ?? (e.abaixo?.length === 1 ? e.abaixo[0] : null);
    if (nota !== null && ERRO.test(nota) && f.erro) {
      if (f.erro.startsWith(`${nota}: `) || bate(nota, f.erro)) r.certos++;
      else mal(e, nota, f.erro);
      r.recados.push(`${e.codigo.trim()}\n      ${f.erro}`);
      return;
    }
    if (f.erro) return mal(e, nota ?? "nada", f.erro);
    for (const d of e.dentro) {
      const i = f.tela.findIndex((t) => bate(d, t));
      if (i < 0) mal(e, d, f.tela.join(" / ") || "nada na tela");
      else {
        r.certos++;
        f.tela.splice(i, 1);
      }
    }
    if (nota !== null || e.abaixo) {
      const escrito = e.abaixo ?? [nota];
      const usaTela = f.tela.length > 0 && (f.nada || f.valor === undefined);
      if (usaTela) {
        if (escrito.length === f.tela.length && escrito.every((t, i) => bate(t, f.tela[i]))) r.certos++;
        else mal(e, escrito.join(" / "), f.tela.join(" / "));
        f.tela = [];
      } else if (f.valor === undefined) r.comuns.push(escrito.join(" / "));
      else if (f.igual || bate(escrito.join(" "), f.valor) || bate(escrito.join(" "), aspas(f.valor))) r.certos++;
      else mal(e, escrito.join(" / "), f.valor);
    }
    pendente.push(...f.tela);
    if (e.fim) {
      if (e.fim.length === pendente.length && e.fim.every((t, i) => bate(t, pendente[i]))) r.certos++;
      else mal(e, e.fim.join(" / "), pendente.join(" / ") || "nada na tela");
      pendente = [];
    }
    if (e.ultimo && pendente.length) {
      r.problemas.push(`${e.codigo}\n      mostrou, sem estar escrito: ${pendente.join(" / ")}`);
      pendente = [];
    }
  });
  for (const s of soltos) r.problemas.push(`um erro que ninguém pegou: ${s}`);
}

/** Roda um módulo já marcado e devolve o que cada comando fez. */
export function rodar(pasta, codigo, esperados) {
  writeFileSync(join(pasta, "secao.mjs"), codigo);
  writeFileSync(join(pasta, "apoio.mjs"), APOIO);
  const fatos = join(pasta, "fatos.json");
  const notas = esperados.map((e) => e.nota ?? e.abaixo?.join("\n") ?? null);
  return new Promise((pronto) => {
    const p = spawn(process.execPath, ["--no-warnings", "--import", join(pasta, "apoio.mjs"), "secao.mjs"], { cwd: pasta, env: { PATH: process.env.PATH, TZ: "America/Sao_Paulo", LANG: "pt_BR.UTF-8", ESPERADO: JSON.stringify(notas), FATOS: fatos }, timeout: 20000 });
    let tela = "";
    p.stdout.on("data", (t) => (tela += t));
    p.stderr.on("data", (t) => (tela += t));
    p.stdin.on("error", () => {});
    p.stdin.end("Rita\n42\n");
    p.on("close", (fim) => {
      try {
        pronto({ ...JSON.parse(readFileSync(fatos, "utf8")), fim, tela });
      } catch {
        pronto({ fatos: {}, soltos: [`o programa nem começou, ou não terminou: ${tela.trim()}`], fim, tela });
      }
    });
  });
}

async function conferir(pasta, blocos) {
  const r = { certos: 0, problemas: [], comuns: [], recados: [] };
  mkdirSync(pasta);
  writeFileSync(join(pasta, "package.json"), '{ "type": "module" }');
  let linhas = [];
  const fins = [];
  for (const bloco of blocos) {
    const nome = bloco[0].match(ARQUIVO);
    if (nome) {
      writeFileSync(join(pasta, nome[1]), bloco.slice(1).join("\n") + "\n");
      if (nome[1].endsWith("js") && !vale(bloco)) r.problemas.push(`${nome[1]} tem um erro de escrita`);
      continue;
    }
    const limpo = semErrosDeEscrita(separar(bloco), linhas, r);
    fins.push([linhas.length + 1, linhas.length + limpo.length]);
    linhas.push(...limpo, "");
  }
  const codigo = linhas.join("\n");
  const motivo = recusa(codigo);
  if (motivo) {
    r.problemas.push(`o Node não aceita: ${motivo}\n${codigo}`);
    return r;
  }
  const [marcado, esperados] = marcar(codigo, r, fins);
  comparar(esperados, await rodar(pasta, marcado, esperados), r);
  return r;
}

/** Confere as seções de uma pasta de capítulos, várias ao mesmo tempo, e conta o que achou. */
export async function principal(conferirSecao) {
  const [capitulos, ...resto] = process.argv.slice(2);
  const so = resto.filter((a) => a !== "--erros");
  const secoes = new Map();
  for (const arquivo of readdirSync(capitulos).filter((a) => a.endsWith(".md")).sort()) {
    if (so.length && !so.includes(arquivo.slice(0, 2))) continue;
    for (const [secao, bloco] of codigos(join(capitulos, arquivo))) secoes.set(secao, [...(secoes.get(secao) ?? []), bloco]);
  }
  const temporaria = mkdtempSync(join(tmpdir(), "conferir-"));
  const resultados = new Map();
  const espera = [...secoes];
  const trabalhar = async () => {
    for (let s; (s = espera.shift()); ) resultados.set(s[0], await conferirSecao(join(temporaria, s[0].replace("+", "x")), s[1]));
  };
  await Promise.all(Array.from({ length: 6 }, trabalhar));
  rmSync(temporaria, { recursive: true });
  let certos = 0, ruins = 0;
  for (const s of secoes.keys()) {
    const r = resultados.get(s);
    certos += r.certos;
    ruins += r.problemas.length;
    if (resto.includes("--erros")) for (const t of r.recados) console.log(`seção ${s}: ${t}`);
    for (const p of r.problemas) console.log(`seção ${s}: PROBLEMA: ${p}`);
  }
  for (const s of secoes.keys()) for (const c of resultados.get(s).comuns) console.log(`seção ${s}: comentário comum, não conferido: ${c}`);
  console.log(`${secoes.size} seções, ${certos} resultados conferidos, ${ruins} problemas`);
  process.exitCode = ruins ? 1 : 0;
}

if (basename(process.argv[1]) === "conferir.mjs" && process.argv[1] === import.meta.filename) await principal(conferir);
