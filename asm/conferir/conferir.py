#!/usr/bin/env python3
"""Monta cada exemplo com o NASM, anda uma instrução de cada vez com o ptrace e compara com os comentários."""

import ctypes
import os
import re
import signal
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(RAIZ.parent / "base")]
import passos
import realce

ORDEM = "r15 r14 r13 r12 rbp rbx r11 r10 r9 r8 rax rcx rdx rsi rdi orig_rax rip cs eflags rsp ss fs_base gs_base ds es fs gs".split()
FLAGS = {"CF": 0, "ZF": 6, "SF": 7, "OF": 11}
NOMES = {}  # {"eax": ("rax", 32)}
for r in ("ax", "bx", "cx", "dx", "si", "di", "bp", "sp"):
    NOMES |= {f"r{r}": (f"r{r}", 64), f"e{r}": (f"r{r}", 32), r: (f"r{r}", 16), (r[0] + "l" if r[1] == "x" else r + "l"): (f"r{r}", 8)}
for n in range(8, 16):
    NOMES |= {f"r{n}": (f"r{n}", 64), f"r{n}d": (f"r{n}", 32), f"r{n}w": (f"r{n}", 16), f"r{n}b": (f"r{n}", 8)}

libc = ctypes.CDLL(None, use_errno=True)
libc.ptrace.argtypes = [ctypes.c_long, ctypes.c_long, ctypes.c_void_p, ctypes.c_void_p]
libc.ptrace.restype = ctypes.c_long


class Processo:
    def __init__(self, exe, args, entrada, saida, pasta):
        (pasta / "entrada").write_bytes(entrada)
        self.vivo, self.sinal = True, 0
        self.pid = os.fork()
        if not self.pid:
            os.chdir(pasta)
            os.dup2(os.open(pasta / "entrada", os.O_RDONLY), 0)
            os.dup2(os.open(saida, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644), 1)
            os.closerange(3, 64)
            libc.ptrace(0, 0, None, None)
            os.execve(exe, [f"./{exe.name}", *args], {"HOME": "/home/ana", "PATH": "/bin"})
        os.waitpid(self.pid, 0)
        self.memoria = os.open(f"/proc/{self.pid}/mem", os.O_RDWR)

    def regs(self):
        dados = (ctypes.c_ulonglong * 27)()
        libc.ptrace(12, self.pid, None, ctypes.addressof(dados))
        r = dict(zip(ORDEM, dados))
        return r | {"pc": r["rip"], "sp": r["rsp"]}

    def _espera(self):
        _, estado = os.waitpid(self.pid, 0)
        if os.WIFEXITED(estado):
            self.vivo = False
            return "saiu", os.WEXITSTATUS(estado)
        if os.WIFSIGNALED(estado):
            self.vivo = False
            return "sinal", os.WTERMSIG(estado)
        s = os.WSTOPSIG(estado)
        if s in (signal.SIGSEGV, signal.SIGFPE, signal.SIGILL, signal.SIGBUS):
            return "sinal", s
        self.sinal = 0 if s == signal.SIGTRAP else s

    def passo(self):
        libc.ptrace(9, self.pid, None, self.sinal)
        return self._espera()

    def ate(self, endereco):
        antes = self.le(endereco, 1)
        os.pwrite(self.memoria, b"\xcc", endereco)
        libc.ptrace(7, self.pid, None, self.sinal)
        if fim := self._espera():
            return fim
        os.pwrite(self.memoria, antes, endereco)
        dados = (ctypes.c_ulonglong * 27)()
        libc.ptrace(12, self.pid, None, ctypes.addressof(dados))
        dados[ORDEM.index("rip")] = endereco
        libc.ptrace(13, self.pid, None, ctypes.addressof(dados))

    def solta(self):
        libc.ptrace(17, self.pid, None, 0)
        return self._espera()

    def le(self, endereco, n):
        return os.pread(self.memoria, n, endereco)

    def acaba(self):
        if self.vivo:
            os.kill(self.pid, signal.SIGKILL)
            os.waitpid(self.pid, 0)
        os.close(self.memoria)


class X64(passos.Alvo):
    comentario = ";"
    salva = "    mov rax, 60\n    mov rdi, 0\n    syscall"
    global_ = "global _start"
    tamanhos = {"db": 1, "dw": 2, "dd": 4, "dq": 8, "resb": 1, "resw": 2, "resd": 4, "resq": 8}
    zerados = dict.fromkeys(ORDEM, 0)
    roda = ()

    def _roda(self, *comando):
        r = subprocess.run([str(c) for c in comando], capture_output=True, text=True)
        return "" if r.returncode == 0 else r.stderr or "falhou"

    def montar(self, fonte, objeto):
        return self._roda("nasm", "-f", "elf64", "-g", "-F", "dwarf", "--before", "cpu x64", "--before", "default abs", "-Werror", "-o", objeto, fonte)

    def compilar(self, fonte, objeto):
        return self._roda("gcc", "-std=gnu17", "-O1", "-fno-pie", "-Wall", "-Werror", "-c", fonte, "-o", objeto)

    def ligar(self, objetos, saida, com_c):
        return self._roda(*(("gcc", "-no-pie") if com_c else ("ld",)), "-z", "noexecstack", "-o", saida, *objetos)

    def linhas(self, exe, fonte):
        saida = subprocess.run(["objdump", "--dwarf=decodedline", exe], capture_output=True, text=True).stdout
        achadas = re.findall(rf"^\S*{re.escape(fonte.name)}\s+(\d+)\s+0x([0-9a-f]+)(?!.*END)", saida, re.M)
        return {int(a, 16): int(n) for n, a in achadas}

    def simbolos(self, exe):
        saida = subprocess.run(["nm", exe], capture_output=True, text=True).stdout
        return {n: int(a, 16) for a, n in re.findall(r"^([0-9a-f]+) \w (\S+)$", saida, re.M)}

    def comecar(self, *tudo):
        return Processo(*tudo)

    def valor(self, regs, nome):
        if nome in FLAGS:
            return regs["eflags"] >> FLAGS[nome] & 1, 1
        if nome in NOMES:
            inteiro, bits = NOMES[nome]
            return regs[inteiro] % 2**bits, bits

    def igual(self, quer, valor, bits):
        return passos.numero(quer) % 2**bits == valor

    def mostra(self, v, bits):
        return f"{v} ({v - 2**bits})" if v >> (bits - 1) and bits > 1 else f"{v} (0x{v:X})"

    def lingua(self, codigo):
        return realce.lingua(codigo, "Assembly x64")

    def preparo(self, pasta, secao):
        if secao == "60":
            (pasta / "convidados.txt").write_text("Maria\nBruno\nClara\n")


def shell(todos):
    """As peças do capítulo 8, a mostrar da seção 44 e o laço da 60 formam um programa só."""
    comeco = "\n\n".join(c for a, s, c in todos if s == "60" and "section ." in c)
    funcoes, soltas = {}, {c for a, s, c in todos if s == "60"}
    for a, s, c in todos:
        if a.name[:2] == "08" and re.match(r"(?:;.*\n)*[a-z_]\w*:\n", c):
            soltas.add(c)
        if (a.name[:2] == "08" and s != "60") or s == "44":
            for f in re.split(r"\n\n(?=;|[a-z_]+:)", "\n\n" + c):
                f = f.strip("\n")
                nome = re.search(r"^([a-z_]\w*):$", f, re.M)
                if nome and re.match(r"(?:;.*\n)*[a-z_]\w*:\n", f):
                    funcoes[nome[1]] = f
    return {"60": comeco + "\n\n" + "\n\n".join(funcoes.values())}, soltas


if __name__ == "__main__":
    passos.main(X64(), RAIZ, shell)
