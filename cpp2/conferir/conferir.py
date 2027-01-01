"""Confere a apostila de C++ avançado com o programa da de C++, que está em cpp/conferir, e mais alguns cabeçalhos."""

import subprocess
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
programa = AQUI.parents[1] / "cpp" / "conferir" / "conferir.py"
sys.exit(subprocess.run([sys.executable, "-B", programa, Path(sys.argv[1]).resolve(), *sys.argv[2:], "--mais", AQUI / "mais.hpp"]).returncode)
