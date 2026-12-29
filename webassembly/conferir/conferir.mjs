// Confere os exemplos de WebAssembly da apostila, e compara com o que está escrito nos comentários.
//
// Quem o chama é o conferir.py da raiz: conferir.py webassembly [capítulos] [--erros]. Precisa do Node 26, do wat2wasm, que vem no
// wabt, e do Rust com o alvo wasm32-unknown-unknown.
//
// A linguagem de cada bloco é a mesma que a página mostra: quem diz é o base/realce.py.
//
// WAT: o bloco vira um módulo. Um que só tem funções, ou só instruções, ganha o que falta em volta.
//     i32.mul        ;; pilha: 3 72               o que há na pilha depois desta linha. "vazia" é quando não há nada
//     i32.add        ;; o wat2wasm recusa         não pode virar um módulo, e o erro é nesta linha
//     ;; expected [i32, i32] but got [i32]        logo abaixo dela: está na mensagem
// Os parâmetros são os da primeira chamada que o JavaScript da seção faz.
//
// Rust: com no_mangle, vira um .wasm. Sem ele, é conferido como na apostila de Rust: valores, "não compila" e "panic".
//
// JavaScript: usa o último módulo, que está em modulo, com o que estiver em importa. Os bytes dele estão em bytes. O resto é como na
// apostila de JavaScript.
//
// CHIP-8: roda em um emulador, e o último comentário, que começa com "no fim:", diz como ficam os registradores.

import { execFile, spawnSync } from "node:child_process";
import { mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { promisify } from "node:util";
import { comparar, marcar, principal, rodar, separar } from "../../javascript/conferir/conferir.mjs";

const RAIZ = dirname(dirname(import.meta.dirname));
const chamar = promisify(execFile);
const PILHA = /;; pilha: (.*)$/;
const RECUSA = /;; o wat2wasm recusa$/;
const DE_RUST = ["--edition=2024", "--crate-name=exemplo", "--crate-type=cdylib", "--target=wasm32-unknown-unknown", "-O", "-Cstrip=debuginfo", "--color=never", "-Awarnings"];

/** A linguagem de cada texto, perguntada de uma vez só ao realce. */
function linguas(textos) {
  const programa = "import json, sys; sys.path.insert(0, sys.argv[1]); from realce import lingua; print(json.dumps([lingua(t, 'WebAssembly') for t in json.load(sys.stdin)]))";
  const r = spawnSync("python3", ["-B", "-c", programa, join(RAIZ, "base")], { input: JSON.stringify(textos), encoding: "utf8" });
  return JSON.parse(r.stdout);
}

/** O módulo inteiro de um bloco de WAT. Devolve também quantas linhas foram postas antes dele. */
function inteiro(linhas) {
  const texto = linhas.join("\n");
  if (/^\(module\b/m.test(texto)) return [texto, 0];
  if (/^\((?:func|import|memory|global|data|table|elem|export|type)\b/m.test(texto)) return [`(module\n${texto}\n)`, 1];
  const nomes = [...new Set([...texto.matchAll(/\blocal\.(?:get|set|tee) (\$\w+)/g)].map((m) => m[1]))].filter((n) => !texto.includes(`(local ${n} `));
  const funcoes = [...new Set([...texto.matchAll(/\bcall (\$\w+)/g)].map((m) => m[1]))];
  const memoria = /\bmemory\.|\.(?:load|store)/.test(texto) ? "(memory 1)" : "";
  // As variáveis de um trecho solto são inteiros, a não ser que ele diga outra coisa. Com o unreachable, pode sobrar algo na pilha.
  return [`(module ${memoria} ${funcoes.map((f) => `(func ${f})`).join(" ")}\n(func (export "trecho") ${nomes.map((n) => `(local ${n} i32)`).join(" ")}\n${texto}\nunreachable\n)\n)`, 2];
}

async function montar(pasta, nome, texto) {
  const fonte = join(pasta, `${nome}.wat`);
  writeFileSync(fonte, texto);
  try {
    await chamar("wat2wasm", [fonte, "-o", join(pasta, `${nome}.wasm`)]);
    return "";
  } catch (e) {
    return e.stderr || String(e);
  }
}

/** Tudo de um módulo que não veio de fora, para uma instância feita só para olhar. */
function deMentira(modulo) {
  const importa = {};
  for (const { module, name, kind } of WebAssembly.Module.imports(modulo)) {
    const valor = { function: () => 0, global: 7, memory: new WebAssembly.Memory({ initial: 1 }), table: new WebAssembly.Table({ initial: 1, element: "anyfunc" }) }[kind];
    (importa[module] ??= {})[name] = valor;
  }
  return importa;
}

/** O que há na pilha depois da linha i: corta a função ali e faz dela um resultado. */
async function pilhaNaLinha(pasta, nome, linhas, i, valores, argumentos) {
  let de = i;
  while (de >= 0 && !/^\s*\(func\b/.test(linhas[de])) de--;
  let ate = de, fundo = 0;
  do {
    const limpa = linhas[ate].replace(/;;.*/, "").replace(/"[^"]*"/g, "");
    fundo += limpa.split("(").length - limpa.split(")").length;
  } while (fundo > 0 && ++ate < linhas.length);
  const cabeca = linhas.slice(de, i + 1).join("\n").replace(/\(result [^)]*\)/, "").replace(/\(export "[^"]*"\)/, "");
  const palpite = valores.map((v) => (v.endsWith("n") ? "i64" : v.includes(".") ? "f64" : "i32"));
  // Um 7 pode ser um i32 ou um f64: se o palpite não servir, tenta todas as misturas.
  const misturas = valores.reduce((m) => m.flatMap((t) => ["i32", "f64", "i64", "f32"].map((q) => [...t, q])), [[]]);
  const tentativas = [palpite, ...(valores.length < 4 ? misturas : [])];
  let motivo = "";
  for (const tipos of tentativas) {
    const abre = cabeca.match(/^\s*\(func(?: \$\w+)?(?:\s+\(param [^)]*\))*/)[0];
    const espia = `${abre.replace("(func", '(func (export "espia") ').replace(/(\(export "espia"\)) ( ?)(\$\w+)/, "$3 $1")} ${tipos.length ? `(result ${tipos.join(" ")})` : ""}${cabeca.slice(abre.length)}\n)`;
    const texto = [...linhas.slice(0, de), espia, ...linhas.slice(ate + 1)].join("\n");
    motivo = await montar(pasta, `${nome}-espia${i}`, texto);
    if (motivo) continue;
    const modulo = new WebAssembly.Module(readFileSync(join(pasta, `${nome}-espia${i}.wasm`)));
    const r = new WebAssembly.Instance(modulo, deMentira(modulo)).exports.espia(...argumentos);
    return (r === undefined ? [] : [r].flat()).map((v) => (typeof v === "bigint" ? `${v}n` : String(v))).join(" ") || "vazia";
  }
  return `não deu para olhar: ${motivo.trim()}`;
}

/** Um bloco de WAT. Devolve o nome do .wasm que saiu dele, ou "". */
async function conferirWat(pasta, nome, linhas, antes, js, r) {
  const marcada = linhas.findIndex((l) => RECUSA.test(l));
  let [texto, somadas] = inteiro(linhas);
  let motivo = await montar(pasta, nome, texto);
  const solto = somadas === 2; // só instruções, para olhar a pilha
  const junto = marcada < 0 && !solto && antes.length && inteiro([...antes.flat(), ...linhas])[0];
  // O módulo tem também o que veio antes na seção, a não ser que este bloco comece outro, com os mesmos nomes.
  if (junto && !(await montar(pasta, `${nome}-junto`, junto))) motivo = await montar(pasta, nome, (texto = junto));
  else if (!motivo && !solto) antes.length = 0;
  if (marcada >= 0) {
    const mensagem = linhas[marcada + 1]?.match(/^\s*;; (.*)$/)?.[1];
    const onde = Number(motivo.match(/\.wat:(\d+):/)?.[1]) - 1 - somadas;
    const certo = motivo && onde === marcada && (!mensagem || motivo.includes(mensagem));
    if (certo) r.certos++;
    else r.problemas.push(`${linhas[marcada].trim()}\n      o wat2wasm disse: ${motivo.trim() || "nada, aceitou"} (linha ${onde + 1} do trecho)`);
    r.recados.push(`${linhas[marcada].trim()}\n      ${motivo.split("\n")[0]}`);
    return "";
  }
  if (motivo) {
    r.problemas.push(`o wat2wasm não aceita: ${motivo.trim()}\n${linhas.join("\n")}`);
    return "";
  }
  const todas = texto.split("\n");
  for (const [i, l] of todas.entries()) {
    const escrito = l.match(PILHA)?.[1].trim();
    if (escrito === undefined) continue;
    if (!linhas.includes(l)) continue; // de um bloco anterior
    let de = i;
    while (de > 0 && !/^\s*\(func\b/.test(todas[de])) de--;
    const publico = todas[de].match(/\(export "(\w+)"\)/)?.[1] ?? todas[de].match(/\(func \$(\w+)/)?.[1];
    const chamada = js.match(new RegExp(`modulo\\.${publico}\\(([^()]*)\\)`))?.[1];
    const obtido = await pilhaNaLinha(pasta, nome, todas, i, escrito === "vazia" ? [] : escrito.split(" "), chamada ? new Function(`return [${chamada}]`)() : []);
    if (obtido === escrito) r.certos++;
    else r.problemas.push(`${l.trim()}\n      na pilha: ${obtido}`);
  }
  return nome;
}

async function conferirRust(pasta, nome, linhas, antes, r) {
  const fonte = join(pasta, `${nome}.rs`);
  const compilar = async (texto) => {
    writeFileSync(fonte, texto);
    try {
      await chamar("rustc", [...DE_RUST, fonte, "-o", join(pasta, `${nome}.wasm`)]);
      return "";
    } catch (e) {
      return e.stderr || String(e);
    }
  };
  if (antes.length && !(await compilar([...antes.flat(), ...linhas].join("\n")))) return nome;
  antes.length = 0; // um bloco que repete um nome começa outro módulo
  const motivo = await compilar(linhas.join("\n"));
  if (!motivo) return nome;
  r.problemas.push(`o Rust não aceita: ${motivo.trim()}`);
  return "";
}

/** Os trechos de Rust que não viram .wasm passam pela conferência da apostila de Rust. */
async function conferirRustSolto(pasta, blocos, r) {
  mkdirSync(join(pasta, "solto"));
  writeFileSync(join(pasta, "solto", "01.md"), `## 1 Solto\n\n${blocos.map((b) => b.map((l) => (l ? `    ${l}` : "")).join("\n")).join("\n\ntexto\n\n")}\n`);
  const { stdout } = await chamar("python3", ["-B", join(RAIZ, "rust/conferir/conferir.py"), join(pasta, "solto"), "--erros"]).catch((e) => e);
  const conta = stdout.match(/(\d+) resultados conferidos, (\d+) trechos que não compilam, (\d+) com aviso, (\d+) com panic, (\d+) problemas/);
  r.certos += conta ? conta.slice(1, 5).reduce((s, n) => s + Number(n), 0) : 0;
  if (!conta || Number(conta[5])) r.problemas.push(`Rust: ${stdout.trim()}`);
  else r.recados.push(...stdout.split("\nComentários")[0].split("\n").filter((l) => l.startsWith("      ")));
  r.comuns.push(...(stdout.match(/Comentários que não são resultado:\n((?: {2}.*\n)*)/)?.[1].trim().split("\n").filter(Boolean).map((l) => l.replace(/^\s*seção 1: /, "")) ?? []));
}

/** Um CHIP-8 pequeno, só com o que os programas da apostila usam. */
function chip8(linhas) {
  const memoria = new Uint8Array(4096), v = new Uint8Array(16), pilha = [];
  let pc = 0x200, i = 0, relogio = 0, fim = 0x200;
  for (const l of linhas) {
    const m = l.match(/^([\dA-F]{3}): ([\dA-F]{4})\b/);
    if (!m) continue;
    const onde = parseInt(m[1], 16);
    memoria.set([parseInt(m[2].slice(0, 2), 16), parseInt(m[2].slice(2), 16)], onde);
    fim = Math.max(fim, onde + 2);
  }
  for (let passo = 0; passo < 5000 && pc < fim; passo++) {
    const op = (memoria[pc] << 8) | memoria[pc + 1];
    if (op === (0x1000 | pc)) break; // salta para si mesma: o programa acabou
    pc += 2;
    const x = (op >> 8) & 15, y = (op >> 4) & 15, n = op & 15, nn = op & 255, nnn = op & 4095, antes = v[x];
    const tipo = op >> 12;
    if (op === 0x00ee) pc = pilha.pop();
    else if (tipo === 1) pc = nnn;
    else if (tipo === 2) [pc] = [nnn, pilha.push(pc)];
    else if (tipo === 3) pc += v[x] === nn ? 2 : 0;
    else if (tipo === 4) pc += v[x] !== nn ? 2 : 0;
    else if (tipo === 5) pc += v[x] === v[y] ? 2 : 0;
    else if (tipo === 9) pc += v[x] !== v[y] ? 2 : 0;
    else if (tipo === 6) v[x] = nn;
    else if (tipo === 7) v[x] += nn;
    else if (tipo === 10) i = nnn;
    else if (tipo === 8 && n < 4) v[x] = [v[y], antes | v[y], antes & v[y], antes ^ v[y]][n];
    else if (tipo === 8 && n === 4) [v[x], v[15]] = [antes + v[y], antes + v[y] > 255 ? 1 : 0];
    else if (tipo === 8 && n === 5) [v[x], v[15]] = [antes - v[y], antes >= v[y] ? 1 : 0];
    else if (tipo === 15 && nn === 0x07) v[x] = relogio;
    else if (tipo === 15 && nn === 0x15) relogio = v[x];
    else if (tipo === 15 && nn === 0x33) memoria.set([Math.floor(v[x] / 100), Math.floor(v[x] / 10) % 10, v[x] % 10], i);
    else if (tipo === 15 && nn === 0x65) v.set(memoria.subarray(i, i + x + 1));
    else throw new Error(`o emulador da conferência não conhece ${op.toString(16)}`);
    if (passo % 12 === 11 && relogio) relogio--;
  }
  return { v, pilha };
}

function conferirChip(linhas, r) {
  const fim = linhas.map((l) => l.match(/\/\/ no fim: (.*)$/)?.[1]).find(Boolean);
  if (!fim) {
    r.comuns.push(`programa de CHIP-8 sem "no fim:": ${linhas[0]}`);
    return;
  }
  const { v } = chip8(linhas);
  const obtido = [...fim.matchAll(/V([\dA-F]) = (\d+)/g)].map((m) => `V${m[1]} = ${v[parseInt(m[1], 16)]}`).join(", ");
  if (obtido === fim) r.certos++;
  else r.problemas.push(`${linhas[0]}...\n      escrito: ${fim}\n      obtido:  ${obtido}`);
}

// O que o programa de cada seção acha pronto: os módulos, já carregados quando ele os usa, e o pouco do navegador que os exemplos citam.
const CARREGAR = `
import { readFileSync } from "node:fs";
export const __bytes = (nome) => new Uint8Array(readFileSync(new URL(nome + ".wasm", import.meta.url)));
export const __modulo = (nome, importa) => {
  let exporta;
  const programa = new WebAssembly.Module(__bytes(nome));
  const pronto = () => (exporta ??= new WebAssembly.Instance(programa, WebAssembly.Module.imports(programa).length ? importa() : {}).exports);
  return new Proxy({}, { get: (_, campo) => pronto()[campo], has: (_, campo) => campo in pronto(), ownKeys: () => Reflect.ownKeys(pronto()), getOwnPropertyDescriptor: (_, campo) => ({ value: pronto()[campo], enumerable: true, configurable: true }) });
};
globalThis.requestAnimationFrame = () => 0;
globalThis.addEventListener ??= () => {};
globalThis.fetch = async () => new Response(__bytes(globalThis.__ultimo), { headers: { "Content-Type": "application/wasm" } });
`;

async function conferir(pasta, blocos) {
  const r = { certos: 0, problemas: [], comuns: [], recados: [] };
  mkdirSync(pasta);
  writeFileSync(join(pasta, "package.json"), '{ "type": "module" }');
  writeFileSync(join(pasta, "carregar.mjs"), CARREGAR);
  const quais = linguas(blocos.map((b) => b.join("\n")));
  const js = blocos.filter((_, i) => quais[i] === "JavaScript").map((b) => b.join("\n")).join("\n");
  const linhas = [], fins = [], solto = [];
  const antes = { WAT: [], Rust: [] };
  const criaModulo = /\b(?:const|let) modulo\b/.test(js), criaBytes = /\b(?:const|let) bytes\b/.test(js), temImporta = /\b(?:const|let) importa\b/.test(js);
  for (const [i, bloco] of blocos.entries()) {
    const nome = `m${i}`;
    let feito = "";
    if (quais[i] === "WAT") {
      feito = await conferirWat(pasta, nome, bloco, antes.WAT, js, r);
      if (inteiro(bloco)[1] === 2) feito = "";
      else if (feito) antes.WAT.push(bloco);
      r.comuns.push(...bloco.map((l) => l.match(/;; (.*)$/)?.[1]).filter((t) => t && !t.startsWith("pilha: ") && !t.startsWith("o wat2wasm")).map((t) => `;; ${t}`));
    } else if (quais[i] === "Rust") {
      if (/wasm_bindgen/.test(bloco.join("\n"))) r.comuns.push("Rust com wasm-bindgen, que é uma biblioteca à parte");
      else if (/no_mangle/.test(bloco.join("\n")) && !/\/\/ (?:não compila|o rustc avisa)$/m.test(bloco.join("\n"))) {
        feito = await conferirRust(pasta, nome, bloco, antes.Rust, r);
        antes.Rust.push(bloco);
      } else solto.push(bloco);
    } else if (quais[i] === "CHIP-8") conferirChip(bloco, r);
    else if (quais[i] === "Terminal") r.comuns.push(...bloco.map((l) => `no terminal: ${l}`));
    else {
      const limpo = separar(bloco);
      fins.push([linhas.length + 1, linhas.length + limpo.length]);
      linhas.push(...limpo, "");
    }
    if (feito) {
      if (!criaModulo) linhas.push(`void (modulo = __modulo("${feito}", () => ${temImporta ? "importa" : "({})"}));`);
      if (!criaBytes) linhas.push(`void (bytes = __bytes("${feito}"));`);
      linhas.push(`void (globalThis.__ultimo = "${feito}");`);
    }
  }
  if (solto.length) await conferirRustSolto(pasta, solto, r);
  if (!fins.length) return r;
  try {
    const [marcado, esperados] = marcar(linhas.join("\n"), r, fins);
    const cabeca = `import { __bytes, __modulo } from "./carregar.mjs"; let ${[criaModulo ? "__m" : "modulo", criaBytes ? "__b" : "bytes"].join(", ")};\n`;
    const feito = await rodar(pasta, cabeca + marcado, esperados);
    // O WASI escreve direto na saída do processo, sem passar pelo console.
    const k = esperados.findIndex((e) => /\bwasi\.start\(/.test(e.codigo));
    if (k >= 0 && feito.tela?.trim()) feito.fatos[k] = { tela: feito.tela.trim().split("\n"), nada: true };
    comparar(esperados, feito, r);
  } catch (e) {
    r.problemas.push(`o Node não aceita: ${e.message}\n${linhas.join("\n")}`);
  }
  return r;
}

await principal(conferir);
