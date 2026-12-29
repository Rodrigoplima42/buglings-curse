#!/usr/bin/env python3
"""Monta cada exemplo com o as, anda uma instrução de cada vez no qemu, pela porta do gdb, e compara com os comentários.

Os exemplos da placa sem Linux rodam no qemu-system-aarch64, e deles se compara o que aparece na tela."""

import os
import re
import shutil
import socket
import struct
import subprocess
import sys
import tempfile
import time
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(RAIZ.parent / "base")]
import passos
import realce

PREFIXO = "aarch64-linux-gnu-"
QEMU = shutil.which("qemu-aarch64-static") or shutil.which("qemu-aarch64")
PLACA = "qemu-system-aarch64 -machine virt -cpu cortex-a72 -nic none -display none -monitor none -serial stdio -kernel".split()
FLAGS = {"N": 31, "Z": 30, "C": 29, "V": 28}
PEDACOS = {"b": (1, "b"), "h": (2, "h"), "s": (4, "i"), "d": (8, "q")}
SYSROOT = next(Path("/usr/aarch64-redhat-linux/sys-root").glob("*/"), None)  # no Fedora, a biblioteca do C para ARM fica aqui
GCC = [f"{PREFIXO}gcc", "-static", "-z", "noexecstack", *([f"--sysroot={SYSROOT}", "-fno-link-libatomic"] if SYSROOT else [])]


class Regs(dict):
    """Os registradores comuns, e os v lidos só quando um comentário fala deles."""

    processo = None

    def v(self, n):
        return self.processo.v(n) if self.processo else bytes(16)


class Processo:
    def __init__(self, exe, args, entrada, saida, pasta):
        (pasta / "entrada").write_bytes(entrada)
        porta = str(pasta / "gdb")
        with open(pasta / "entrada", "rb") as e, open(saida, "wb") as s:
            self.qemu = subprocess.Popen([QEMU, "-cpu", "cortex-a76", "-g", porta, "-0", f"./{exe.name}", str(exe), *args], stdin=e, stdout=s, stderr=subprocess.DEVNULL, cwd=pasta, env={"HOME": "/home/ana", "PATH": "/bin"})
        self.fio = socket.socket(socket.AF_UNIX)
        for _ in range(500):
            try:
                self.fio.connect(porta)
                break
            except OSError:
                time.sleep(0.01)
        self.resto = b""
        self.pede("qSupported")

    def pede(self, texto):
        corpo = texto.encode()
        self.fio.sendall(b"$%s#%02x" % (corpo, sum(corpo) % 256))
        while not (m := re.search(rb"\$([^#]*)#..", self.resto)):
            novo = self.fio.recv(65536)
            if not novo:
                return "X09"
            self.resto += novo
        self.resto = self.resto[m.end() :]
        self.fio.sendall(b"+")
        return m[1].decode()

    def _parou(self, r):
        if r[0] == "W":
            return "saiu", int(r[1:3], 16)
        if r[0] == "X" or int(r[1:3], 16) != 5:
            return "sinal", int(r[1:3], 16)

    def regs(self):
        b = bytes.fromhex(self.pede("g")[: 33 * 16 + 8])
        r = Regs(zip([*(f"x{n}" for n in range(31)), "sp", "pc", "pstate"], struct.unpack("<33QI", b)))
        r.processo = self
        return r

    def v(self, n):
        return bytes.fromhex(self.pede(f"p{34 + n:x}"))

    def passo(self):
        pc = self.regs()["pc"]
        if self.le(pc, 4) == b"\x01\x00\x00\xd4":  # em um svc, o passo do qemu anda duas instruções
            return self.ate(pc + 4)
        return self._parou(self.pede("s"))

    def ate(self, endereco):
        self.pede(f"Z0,{endereco:x},4")
        fim = self._parou(self.pede("c"))
        if not fim:
            self.pede(f"z0,{endereco:x},4")
        return fim

    def solta(self):
        return self._parou(self.pede("c"))

    def le(self, endereco, n):
        return bytes.fromhex(self.pede(f"m{endereco:x},{n:x}"))

    def acaba(self):
        self.fio.close()
        self.qemu.kill()
        self.qemu.wait()


class Arm(passos.Alvo):
    comentario = "//"
    salva = "    mov x0, #0\n    mov x8, #93\n    svc #0"
    texto = ".text"
    global_ = ".global _start"
    chamada = re.compile(r"blr?\b(?!\.)")
    pedido = re.compile(r"svc\b")
    tamanhos = {"byte": 1, "ascii": 1, "asciz": 1, "hword": 2, "word": 4, "quad": 8, "skip": 8}
    zerados = Regs(dict.fromkeys([*(f"x{n}" for n in range(31)), "sp", "pc", "pstate"], 0))
    roda = (QEMU,)

    def _roda(self, *comando):
        r = subprocess.run([str(c) for c in comando], capture_output=True, text=True)
        return "" if r.returncode == 0 else r.stderr or "falhou"

    def montar(self, fonte, objeto):
        return self._roda(f"{PREFIXO}as", "-march=armv8.1-a", "-g", "--fatal-warnings", "-o", objeto, fonte)

    def compilar(self, fonte, objeto):
        return self._roda(*GCC, "-std=gnu17", "-O1", "-Wall", "-Werror", "-c", fonte, "-o", objeto)

    def ligar(self, objetos, saida, com_c, *mais):
        return self._roda(*(GCC if com_c else (f"{PREFIXO}ld", "-z", "noexecstack")), *mais, "-o", saida, *objetos)

    def linhas(self, exe, fonte):
        saida = subprocess.run([f"{PREFIXO}objdump", "--dwarf=decodedline", exe], capture_output=True, text=True).stdout
        achadas = re.findall(rf"^\S*{re.escape(fonte.name)}\s+(\d+)\s+0x([0-9a-f]+)(?!.*END)", saida, re.M)
        return {int(a, 16): int(n) for n, a in achadas}

    def simbolos(self, exe):
        saida = subprocess.run([f"{PREFIXO}nm", exe], capture_output=True, text=True).stdout
        return {n: int(a, 16) for a, n in re.findall(r"^([0-9a-f]+) \w (\S+)$", saida, re.M)}

    def comecar(self, *tudo):
        return Processo(*tudo)

    def valor(self, regs, nome):
        if nome in FLAGS:
            return regs["pstate"] >> FLAGS[nome] & 1, 1
        if m := re.fullmatch(r"([xw])(\d+)", nome):
            return (regs[nome.replace("w", "x")] % (2**64 if m[1] == "x" else 2**32), 64 if m[1] == "x" else 32) if int(m[2]) < 31 else None
        if m := re.fullmatch(r"([ds])(\d+)", nome):
            tipo, n = ("<d", 8) if m[1] == "d" else ("<f", 4)
            return struct.unpack(tipo, regs.v(int(m[2]))[:n])[0], "virgula"
        if m := re.fullmatch(r"v(\d+)\.(\d+)([bhsd])", nome):
            n, tipo = PEDACOS[m[3]]
            return list(struct.unpack(f"<{m[2]}{tipo}", regs.v(int(m[1]))[: n * int(m[2])])), "pedacos"

    def igual(self, quer, valor, bits):
        if bits == "virgula":
            return repr(valor) == repr(float(quer))
        if bits == "pedacos":
            return [int(x) for x in quer.strip("[]").split(",")] == valor
        return passos.numero(quer) % 2**bits == valor

    def mostra(self, v, bits):
        if isinstance(bits, str):
            return repr(v)
        return f"{v} ({v - 2**bits})" if v >> (bits - 1) and bits > 1 else f"{v} (0x{v:X})"

    def lingua(self, codigo):
        return realce.lingua(codigo, "Assembly ARM")

    def preparo(self, pasta, secao):
        """Os comandos com os nomes que a apostila usa, sejam quais forem os desta máquina."""
        nomes = pasta / ".nomes"
        nomes.mkdir()
        (nomes / "qemu-aarch64").symlink_to(QEMU)
        gcc = nomes / f"{PREFIXO}gcc"
        gcc.write_text(f'#!/bin/sh\nexec {shutil.which(GCC[0])} {" ".join(GCC[4:])} "$@"\n')
        gcc.chmod(0o755)
        os.environ["PATH"] = f"{nomes}:{os.environ['PATH']}"

    def especial(self, codigo, pasta):
        if "hvc #0" not in codigo or "_start:" not in codigo:
            return None
        (pasta / "placa.s").write_text(codigo + "\n")
        if erro := self.montar(pasta / "placa.s", pasta / "placa.o") or self.ligar([pasta / "placa.o"], pasta / "placa", False, "-Ttext=0x40080000"):
            return 0, [erro]
        r = subprocess.run([*PLACA, str(pasta / "placa")], capture_output=True, text=True, timeout=60, stdin=subprocess.DEVNULL)
        quer = re.findall(r"// tela: (.*)", codigo)
        return 1, [] if [r.stdout.strip()] == quer else [f"na placa: {r.stdout!r} {r.stderr}"]


def sistema(todos):
    """As peças do capítulo 8 formam um programa só, que a última seção liga na placa."""
    capitulo = [(s, c) for a, s, c in todos if a.name[:2] == "08"]
    comeco = [c for s, c in capitulo if s == "60" and re.search(r"^(\.global|\.data|\.bss)", c)]
    macros = [c for s, c in capitulo if c.startswith(".macro")]
    inicial, dados = comeco[0], comeco[1:]
    equs = "\n".join(l for l in inicial.split("\n") if l.startswith(".equ"))
    funcoes, soltas = {}, set(comeco + macros) | {c for s, c in capitulo if s == "50" and "uma_funcao" in c}
    for s, c in capitulo:
        # As que não dependem da placa também são conferidas sozinhas; as outras, só no sistema montado.
        if re.match(r"(?://.*\n)*(?:\.balign 2048\n)?[a-z_]\w*:\n", c):
            soltas.add(c)
        for f in re.split(r"\n\n(?=//|[a-z_]+:)", "\n\n" + c):
            f = f.strip("\n")
            if (nome := re.search(r"^([a-z_]\w*):$", f, re.M)) and re.match(r"(?://.*\n)*(?:\.balign 2048\n)?[a-z]\w*:\n", f):
                funcoes[nome[1]] = f
    partes = [equs, *macros, inicial.replace(equs + "\n", ""), *funcoes.values(), *dados]
    return {"60": "\n\n".join(partes)}, soltas


if __name__ == "__main__":
    passos.main(Arm(), RAIZ, sistema)
