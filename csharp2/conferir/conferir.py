"""Confere a apostila de C# avançado com o programa da de C#, que está em csharp/conferir."""

import subprocess
import sys
from pathlib import Path

capitulos = Path(sys.argv[1]).resolve()
pasta = Path(__file__).resolve().parents[2] / "csharp" / "conferir"
sys.exit(subprocess.run(["dotnet", "run", "conferir.cs", "--", capitulos, *sys.argv[2:]], cwd=pasta).returncode)
