"""Integrity and exact replay; Python 3.10+ standard library."""
from hashlib import sha256
from pathlib import Path
import subprocess
import sys
base=Path(__file__).resolve().parent
for line in (base/'SHA256SUMS').read_text(encoding="utf-8").splitlines():
    digest,name=line.split('  ',1)
    if Path(name).name != name or sha256((base/name).read_bytes()).hexdigest()!=digest:
        raise SystemExit("Manifest mismatch for "+name)
    print("verified",name,flush=True)
for script,output in [('verify.py','exact.txt'),('coupling.py','coupling.txt')]:
    text=subprocess.check_output([sys.executable,'-I',str(base/script)],cwd=base)
    if text.replace(b'\r\n',b'\n')!=(base/output).read_bytes():
        raise SystemExit("Output mismatch for "+output)
    print(output, "matched",flush=True)
print('All checks passed.')
