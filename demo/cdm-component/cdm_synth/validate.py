"""Validate CDM TradeState JSON files (or an .ndjson file) with the official CDM Python model.

    python -m cdm_synth.validate out/trades out/trades.ndjson
"""
import sys
from pathlib import Path
from .model import CDM_VERSION, load_serialized


def _docs(path: Path):
    if path.is_dir():
        for f in sorted(path.glob("*.json")):
            yield f.name, f.read_text()
    elif path.suffix == ".ndjson":
        for i, line in enumerate(path.read_text().splitlines(), 1):
            if line.strip():
                yield f"{path.name}:{i}", line
    else:
        yield path.name, path.read_text()


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    ok = bad = 0
    for arg in argv:
        for name, text in _docs(Path(arg)):
            try:
                load_serialized(text); ok += 1
            except Exception as e:
                bad += 1; print(f"INVALID {name}: {str(e)[:300]}")
    print(f"{ok} valid, {bad} invalid (finos-cdm {CDM_VERSION})")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
