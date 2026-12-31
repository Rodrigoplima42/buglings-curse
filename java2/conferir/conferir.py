"""Confere a apostila de Java avançado com o programa da de Java, que está em java/conferir."""

import subprocess
import sys
from pathlib import Path

capitulos = Path(sys.argv[1]).resolve()
programa = Path(__file__).resolve().parents[2] / "java" / "conferir" / "Conferir.java"
sys.exit(subprocess.run(["java", "-XX:TieredStopAtLevel=1", programa, capitulos, *sys.argv[2:]]).returncode)
