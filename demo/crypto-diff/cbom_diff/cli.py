import argparse, json, sys
from pathlib import Path

from . import __version__
from .declared import load_declared
from .diff import run_diff
from .observed import load_observed
from .report import to_json, to_markdown
from .simulate import write as write_cbom


def _validate_cbom(path: str) -> bool:
    try:
        from cyclonedx.schema import SchemaVersion
        from cyclonedx.validation.json import JsonStrictValidator
    except ImportError:
        print("warning: cyclonedx-python-lib not installed; skipping CBOM schema validation", file=sys.stderr)
        return True
    text = Path(path).read_text()
    spec = json.loads(text).get("specVersion", "1.6")
    errs = JsonStrictValidator(SchemaVersion.from_version(spec)).validate_str(text)
    if errs is not None:
        print(f"CBOM is not valid CycloneDX {spec}: {str(errs)[:500]}", file=sys.stderr)
        return False
    return True


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="cbom_diff", description="Declared (CALM) vs observed (CBOM) cryptography diff.")
    ap.add_argument("--version", action="version", version=__version__)
    sub = ap.add_subparsers(dest="cmd", required=True)
    d = sub.add_parser("diff", help="compare a CALM architecture with a CBOM")
    d.add_argument("--architecture", required=True)
    d.add_argument("--cbom", required=True)
    d.add_argument("--out-dir", default="out")
    d.add_argument("--fail-on", choices=["high", "medium", "low", "info", "never"], default="high")
    d.add_argument("--validate", action="store_true", help="validate the CBOM against the CycloneDX schema first")
    s = sub.add_parser("simulate", help="write a simulated CBOM derived from the architecture plus deliberate drift")
    s.add_argument("--architecture", required=True)
    s.add_argument("--out", required=True)
    s.add_argument("--timestamp", default="2026-12-05T00:00:00Z")
    s.add_argument("--scenario", choices=["default", "faithful"], default="default",
                   help="default: deliberate drift; faithful: observed equals declared (baseline)")
    s.add_argument("--validate", action="store_true")
    a = ap.parse_args(argv)

    if a.cmd == "simulate":
        write_cbom(a.architecture, a.out, a.timestamp, a.scenario)
        print(f"wrote simulated CBOM to {a.out}")
        return 0 if (not a.validate or _validate_cbom(a.out)) else 2

    try:
        if a.validate and not _validate_cbom(a.cbom):
            return 2
        decl = load_declared(a.architecture)
        obs = load_observed(a.cbom, {(x.node, x.asset) for x in decl.assets})
    except (OSError, ValueError, KeyError) as e:
        print(f"input error: {e}", file=sys.stderr)
        return 2
    res = run_diff(decl, obs, a.fail_on)
    out = Path(a.out_dir); out.mkdir(parents=True, exist_ok=True)
    (out / "report.md").write_text(to_markdown(decl, obs, res))
    (out / "findings.json").write_text(json.dumps(to_json(decl, obs, res), indent=2) + "\n")
    s = res.summary
    detail = ", ".join(f"{v} {k}" for k, v in s["by_severity"].items() if v)
    print(f"{s['verdict']}: {s['findings']} findings" + (f" ({detail})" if detail else "") + "; "
          f"coverage {res.coverage['percent']:g}% vs target {res.coverage['target']}")
    print(f"wrote {out}/report.md and {out}/findings.json")
    return 1 if s["verdict"] == "FAIL" and a.fail_on != "never" else 0
