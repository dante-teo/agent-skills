import runpy
import shutil
import sys
from types import SimpleNamespace
from pathlib import Path

out = Path(sys.argv[sys.argv.index("--out") + 1])
shutil.disk_usage = lambda path: SimpleNamespace(free=0 if any(out.glob("*.png")) else 100)
runpy.run_path(sys.argv.pop(), run_name="__main__")
