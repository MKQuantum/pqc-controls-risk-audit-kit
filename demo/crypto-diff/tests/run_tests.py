"""Tiny runner so no test framework is needed:  python tests/run_tests.py"""
import importlib, pathlib, sys, traceback
root = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(root.parent)); sys.path.insert(0, str(root))
failed = total = 0
for f in sorted(root.glob("test_*.py")):
    mod = importlib.import_module(f.stem)
    for name in dir(mod):
        if name.startswith("test_"):
            total += 1
            try:
                getattr(mod, name)()
            except Exception:
                failed += 1; print(f"FAIL {f.stem}.{name}"); traceback.print_exc()
print(f"{total - failed}/{total} tests passed")
sys.exit(1 if failed else 0)
