#!/usr/bin/env python3
import subprocess, sys, pathlib
script = pathlib.Path(__file__).parent.parent / "skills/otterly-health-lite/scripts/sleep_score.py"
cases = [(["--hours","8","--regularity","1","--interruptions","0"], "100"),
         (["--hours","7.5","--regularity","0.8","--interruptions","1"], "86"),
         (["--hours","4","--regularity","0","--interruptions","4"], "25")]
ok = True
for args, want in cases:
    got = subprocess.check_output([sys.executable, str(script), *args]).decode().strip()
    print(args, got, "want", want)
    ok &= got == want
print("PASS" if ok else "FAIL"); sys.exit(0 if ok else 1)
