"""Generate synthetic, CDM-valid trades for the toy bank.

    python -m cdm_synth.generate --count 50 --seed 42 --out out
"""
import argparse, hashlib, json, random, sys
from datetime import date, timedelta
from pathlib import Path

from . import products as P
from .identifiers import fake_isin
from .model import CDM_VERSION, to_cdm
from .parties import COUNTERPARTIES, HOME, ISSUERS, make_parties

GENERATOR_VERSION = "0.1.0"
FX_PAIRS = [("EUR", "USD", 1.05, 1.15), ("GBP", "USD", 1.20, 1.35), ("USD", "CHF", 0.84, 0.95)]


def _weekday_before(d: date) -> date:
    while d.weekday() >= 5:
        d -= timedelta(days=1)
    return d


def _pick_pair(rng, parties):
    """Toy Bank is on one side of every trade; side is random."""
    other = rng.choice([n for n in COUNTERPARTIES if n != HOME])
    a, b = parties[HOME], parties[other]
    return (a, b) if rng.random() < 0.5 else (b, a)


def build(rng, parties, isins, as_of, n, kind):
    p1, p2 = _pick_pair(rng, parties)
    trade_date = _weekday_before(as_of - timedelta(days=rng.randint(0, 20)))
    if kind == "repo":
        ccy = rng.choice(["USD", "EUR", "GBP"])
        isin, issuer = rng.choice(isins)
        doc, facts = P.repo(
            p1, p2, parties[issuer], trade_date, rng.choice([1, 7, 14, 30, 91, 182]),
            nominal=round(rng.uniform(5e6, 250e6), -5), price=round(rng.uniform(0.97, 1.04), 4),
            haircut=rng.choice([0.005, 0.01, 0.02, 0.05]), rate=round(rng.uniform(0.005, 0.055), 5),
            ccy=ccy, isin=isin, uti_no=n)
    else:
        base, quote, lo, hi = rng.choice(FX_PAIRS)
        tenor = rng.choice([7, 30, 91, 182, 365])
        spot = round(rng.uniform(lo, hi), 4)
        points = round(spot * rng.uniform(-0.01, 0.01) * tenor / 365, 6)
        doc, facts = P.fx_forward(p1, p2, trade_date, tenor, base, quote,
                                  base_amount=round(rng.uniform(1e6, 100e6), -5), spot=spot,
                                  fwd_points=points, uti_no=n)
    facts.update(product=kind, trade_date=trade_date, uti=doc["trade"]["tradeIdentifier"][0]["assignedIdentifier"][0]["identifier"]["@data"],
                 party1=p1["name"], party2=p2["name"], party1_lei=p1["lei"], party2_lei=p2["lei"])
    return doc, facts


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--count", type=int, default=50)
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--out", default="out")
    ap.add_argument("--as-of", default="2026-12-01", help="reference date (YYYY-MM-DD); trade dates fall in the 20 days before it")
    ap.add_argument("--repo-share", type=float, default=0.5, help="share of repos; the rest are FX forwards")
    a = ap.parse_args(argv)

    rng = random.Random(a.seed)
    as_of = date.fromisoformat(a.as_of)
    parties = make_parties(rng)
    isins = [(fake_isin(rng), rng.choice(ISSUERS)) for _ in range(8)]
    out = Path(a.out); (out / "trades").mkdir(parents=True, exist_ok=True)
    manifest, lines = [], []
    for n in range(1, a.count + 1):
        kind = "repo" if rng.random() < a.repo_share else "fx_forward"
        doc, facts = build(rng, parties, isins, as_of, n, kind)
        try:
            obj = to_cdm(doc)          # full CDM validation; refuse to emit anything invalid
        except Exception as e:
            sys.exit(f"trade {n} ({kind}) failed CDM validation: {str(e)[:400]}")
        text = obj.rune_serialize()    # canonical CDM JSON (with @model/@type/@version envelope)
        fname = f"trades/{facts['uti']}.json"
        (out / fname).write_text(text + "\n")
        lines.append(json.dumps(json.loads(text), separators=(",", ":")))
        manifest.append({"uti": facts["uti"], "product": kind, "file": fname,
                         "sha256": hashlib.sha256(text.encode()).hexdigest(),
                         "trade_date": facts["trade_date"].isoformat(), "maturity_date": facts["maturity"].isoformat(),
                         "years_to_maturity": round((facts["maturity"] - facts["trade_date"]).days / 365.25, 2),
                         "notional": facts["notional"], "currency": facts["ccy"],
                         "party1": facts["party1"], "party2": facts["party2"],
                         "party1_lei": facts["party1_lei"], "party2_lei": facts["party2_lei"]})
    (out / "trades.ndjson").write_text("\n".join(lines) + "\n")
    meta = {"synthetic": True, "generator": "cdm_synth", "generator_version": GENERATOR_VERSION, "cdm_version": CDM_VERSION,
            "seed": a.seed, "as_of": a.as_of, "count": a.count,
            "by_product": {k: sum(1 for m in manifest if m["product"] == k) for k in ("repo", "fx_forward")},
            "max_years_to_maturity": max((m["years_to_maturity"] for m in manifest), default=0),
            "note": "All parties, LEIs, ISINs and amounts are fictional. LEIs use prefix TOYB00 and ISINs use country code XX."}
    (out / "manifest.json").write_text(json.dumps({"metadata": meta, "trades": manifest}, indent=2) + "\n")
    print(f"wrote {a.count} CDM-valid trades to {out}/ (finos-cdm {CDM_VERSION})")


if __name__ == "__main__":
    main()
