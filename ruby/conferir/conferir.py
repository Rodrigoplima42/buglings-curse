"""Chama o conferidor de Ruby, que é escrito em Ruby."""
import subprocess
import sys
from pathlib import Path

sys.exit(subprocess.run(["ruby", "-W0", Path(__file__).with_name("conferir.rb"), *sys.argv[1:]]).returncode)
