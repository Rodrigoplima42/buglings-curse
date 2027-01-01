"""Confere a apostila de Rust avançado com o programa da de Rust, que está em rust/conferir."""

import subprocess
import sys
from pathlib import Path

programa = Path(__file__).resolve().parents[2] / "rust" / "conferir" / "conferir.py"
sys.exit(subprocess.run([sys.executable, "-B", programa, Path(sys.argv[1]).resolve(), *sys.argv[2:]]).returncode)
