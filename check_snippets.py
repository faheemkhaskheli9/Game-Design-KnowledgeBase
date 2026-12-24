"""Run every ```python block in the topic files and fail if one errors:  python check_snippets.py"""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).parent
failed = total = 0
for path in sorted(ROOT.rglob("*.md")):
    if path.relative_to(ROOT).parts[0].startswith("."):
        continue
    for n, code in enumerate(re.findall(r"^```python\n(.*?)^```", path.read_text(encoding="utf-8"), re.S | re.M), 1):
        total += 1
        try:
            run = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, timeout=60)
            error = run.stderr if run.returncode else ""
        except subprocess.TimeoutExpired:
            error = "timed out after 60 s"
        if error:
            failed += 1
            print(f"{path.relative_to(ROOT).as_posix()} snippet {n}:\n{error}")
print(f"{total} snippets, {failed} failed")
sys.exit(bool(failed))
