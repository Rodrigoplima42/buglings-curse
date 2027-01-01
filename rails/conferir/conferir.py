"""Chama o conferidor de Rails, que é escrito em Ruby.

O Rails vem da pasta do railings, ao lado desta, só para ler. Sem ela, das gems instaladas no computador."""
import os
import subprocess
import sys
import tempfile
from pathlib import Path

AQUI = Path(__file__).resolve().parent
curso = next((p for p in (AQUI.parents[2] / "claudelings").glob("railings*") if (p / ".gems").is_dir()), None)
comando = ["ruby", "-W0"]
with tempfile.TemporaryDirectory() as pasta:
    ambiente = os.environ | {"LC_ALL": "C.UTF-8", "TZ": "UTC"}
    if curso:
        ambiente |= {"BUNDLE_GEMFILE": str(curso / "Gemfile"), "BUNDLE_PATH": str(curso / ".gems"), "BUNDLE_FROZEN": "true", "BUNDLE_APP_CONFIG": pasta}
        comando.append("-rbundler/setup")
    sys.exit(subprocess.run([*comando, str(AQUI / "conferir.rb"), pasta, *sys.argv[1:]], env=ambiente).returncode)
