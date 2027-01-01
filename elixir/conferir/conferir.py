"""Chama o conferidor de Elixir, que é escrito em Elixir."""
import subprocess
import sys
from pathlib import Path

sys.exit(subprocess.run(["elixir", Path(__file__).with_name("conferir.exs"), *sys.argv[1:]], stdin=subprocess.DEVNULL).returncode)
