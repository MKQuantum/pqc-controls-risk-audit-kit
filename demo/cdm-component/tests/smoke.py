"""Smoke test: output is deterministic for a seed and every trade passes CDM validation.
Run from the component root:  python tests/smoke.py
"""
import json, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def run(args):
    r = subprocess.run([sys.executable, "-m", *args], cwd=ROOT, capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr
    return r.stdout


with tempfile.TemporaryDirectory() as t1, tempfile.TemporaryDirectory() as t2:
    for out in (t1, t2):
        run(["cdm_synth.generate", "--count", "8", "--seed", "3", "--out", out])
    h1 = [m["sha256"] for m in json.load(open(f"{t1}/manifest.json"))["trades"]]
    h2 = [m["sha256"] for m in json.load(open(f"{t2}/manifest.json"))["trades"]]
    assert h1 == h2, "same seed must give identical trades"
    print(run(["cdm_synth.validate", f"{t1}/trades", f"{t1}/trades.ndjson"]).strip())
    m = json.load(open(f"{t1}/manifest.json"))["metadata"]
    assert m["synthetic"] is True
print("smoke test passed")
