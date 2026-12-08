"""Compare declared cryptography (CALM) with observed cryptography (CBOM)."""
from dataclasses import asdict, dataclass, field
from typing import Dict, List, Optional

from .declared import Declared
from .normalize import clean_declared, compare_algorithms, parse_algorithm, parse_version
from .observed import Observed, ObservedAsset

SEV_ORDER = {"high": 0, "medium": 1, "low": 2, "info": 3}
KEY_NODES = ("kms", "internal-ca")


@dataclass
class Finding:
    id: str
    severity: str
    status: str          # mismatch | drift-stronger | drift-different | not-observed | undeclared | orphan | weak | coverage | unparseable
    kind: str            # asset | connection | undeclared | coverage
    location: str
    title: str
    declared: str
    observed: str
    note: str
    control: str


@dataclass
class Result:
    findings: List[Finding] = field(default_factory=list)
    comparisons: List[dict] = field(default_factory=list)
    coverage: dict = field(default_factory=dict)
    exposure: dict = field(default_factory=dict)
    summary: dict = field(default_factory=dict)


def _kclass(a) -> str:
    """Key-exchange protection class: classical | hybrid | pqc | unknown."""
    if a is None: return "unknown"
    return {"classical-asym": "classical", "hybrid": "hybrid", "pqc": "pqc"}.get(a.cls, "unknown")


def _label(a) -> str:
    return a.label if a else "not reported"


def _rel_to_finding(relation: str, detail: str):
    """(severity, status) for a declared-vs-observed relation."""
    return {"weaker": ("high", "mismatch"), "stronger": ("info", "drift-stronger"),
            "different": ("low", "drift-different"), "unparseable": ("low", "unparseable")}[relation]


def run_diff(declared: Declared, observed: Observed, fail_on: str = "high") -> Result:
    res = Result()
    raw: List[dict] = []

    def add(severity, status, kind, location, title, decl, obs, note, control):
        raw.append(dict(severity=severity, status=status, kind=kind, location=location, title=title,
                        declared=decl, observed=obs, note=note, control=control))

    total = seen = 0

    # ---- declared crypto assets on nodes
    for a in declared.assets:
        total += 1
        ctl = "PQC-KMS-01" if a.node in KEY_NODES else "PQC-INV-01"
        loc = f"{a.node}/{a.asset}"
        o = observed.assets.get((a.node, a.asset))
        if not o:
            sev = "medium" if a.node in KEY_NODES else "low"
            add(sev, "not-observed", "asset", loc, "Declared crypto asset not observed", a.algorithm, "no scan evidence",
                "Coverage gap: extend discovery (key-store export, code or config scan) to this asset.", ctl)
            res.comparisons.append(dict(scope="asset", location=loc, field="algorithm", declared=a.algorithm,
                                        observed=None, status="not-observed"))
            continue
        seen += 1
        d_alg, o_alg = parse_algorithm(a.algorithm), o.algo
        status = "same"
        if o_alg is None:
            status = "unparseable"
            add("low", "unparseable", "asset", loc, "Observed asset has no algorithm information", a.algorithm, o.name,
                "The CBOM entry does not reference an algorithm component.", ctl)
        else:
            rel, detail = compare_algorithms(d_alg, o_alg)
            status = rel
            if rel != "same":
                sev, st = _rel_to_finding(rel, detail)
                add(sev, st, "asset", loc, f"Algorithm differs from declaration ({rel})", a.algorithm,
                    f"{o_alg.label} ({o.kind}{', ' + o.detail if o.detail else ''})", detail, ctl)
            if o_alg.weak and rel != "weaker":
                add("high", "weak", "asset", loc, "Weak cryptography observed", a.algorithm, _label(o_alg),
                    o_alg.weak_reason, ctl)
        for sig in o.extra_algos:
            if sig.weak:
                add("high", "weak", "asset", loc, "Certificate signed with a deprecated algorithm", a.algorithm,
                    sig.label, sig.weak_reason, ctl)
        res.comparisons.append(dict(scope="asset", location=loc, field="algorithm", declared=a.algorithm,
                                    observed=_label(o_alg), status=status, observed_by=o.observed_by))

    # ---- declared connections
    for c in declared.connections:
        if c.observe_only:
            res.comparisons.append(dict(scope="connection", location=c.rel, field="*", declared="observer link",
                                        observed=None, status="excluded"))
            continue
        total += 1
        o = observed.protocols.get(c.rel)
        involves_3p = [n for n in (c.source, c.destination) if n in declared.third_party]
        hndl_high = any(declared.hndl.get(n) == "high" for n in (c.source, c.destination))
        if not o:
            if involves_3p:
                add("low", "not-observed", "connection", c.rel, "Third-party link not observable", c.pqc_status,
                    "no scan evidence", f"Crypto is controlled by {involves_3p[0]}; obtain an attestation instead of a scan.",
                    "PQC-3P-01")
            else:
                add("medium" if hndl_high else "low", "not-observed", "connection", c.rel, "Declared connection not observed",
                    f"{c.version}, {c.key_exchange}", "no scan evidence",
                    "Coverage gap" + (": this link carries high-HNDL data, so observing it is a priority." if hndl_high else "."),
                    "PQC-TLS-01")
            res.comparisons.append(dict(scope="connection", location=c.rel, field="*", declared=c.pqc_status,
                                        observed=None, status="not-observed"))
            continue
        seen += 1
        bad = False
        # version
        dv, ov = parse_version(c.version), o.version
        if dv and ov and dv[0] == ov[0]:
            if ov[1] < dv[1]:
                bad = True
                add("high", "mismatch", "connection", c.rel, "Protocol version lower than declared", c.version,
                    f"{o.proto_type.upper()} {o.version_raw}", "Downgrade relative to the declared design.", "PQC-TLS-01")
            elif ov[1] > dv[1]:
                bad = True
                add("info", "drift-stronger", "connection", c.rel, "Protocol version higher than declared", c.version,
                    f"{o.proto_type.upper()} {o.version_raw}", "Update the model.", "PQC-TLS-01")
        elif dv and not ov:
            add("low", "unparseable", "connection", c.rel, "Protocol version not reported", c.version, "not reported",
                "Scanner did not report a version.", "PQC-TLS-01")
        if ov and ov[0] == "tls" and ov[1] < 1.2:
            bad = True
            add("high", "weak", "connection", c.rel, "Deprecated protocol version observed", c.version,
                f"TLS {o.version_raw}", "TLS older than 1.2 is deprecated.", "PQC-TLS-01")
        # key exchange and authentication
        for fld, d_txt, o_alg in (("key-exchange", c.key_exchange, o.kex), ("authentication", c.authentication, o.auth)):
            if not d_txt:
                continue
            if o_alg is None:
                add("low", "unparseable", "connection", c.rel, f"{fld} not reported", d_txt, "not reported",
                    "Scanner did not report this field.", "PQC-TLS-01")
                continue
            rel, detail = compare_algorithms(parse_algorithm(d_txt), o_alg)
            if rel != "same":
                bad = True
                sev, st = _rel_to_finding(rel, detail)
                note = detail + (f" (declared pqc-status: {c.pqc_status})" if fld == "key-exchange" else "")
                add(sev, st, "connection", c.rel, f"{fld.capitalize()} differs from declaration ({rel})",
                    clean_declared(d_txt), o_alg.label, note, "PQC-TLS-01")
            if o_alg.weak and rel != "weaker":
                bad = True
                add("high", "weak", "connection", c.rel, f"Weak {fld} observed", clean_declared(d_txt), o_alg.label,
                    o_alg.weak_reason, "PQC-TLS-01")
        res.comparisons.append(dict(scope="connection", location=c.rel, field="*", declared=c.pqc_status,
                                    observed=f"{o.proto_type.upper()} {o.version_raw} / {_label(o.kex)} / {_label(o.auth)}",
                                    status="differs" if bad else "same", observed_by=o.observed_by))

    # ---- observed but not declared
    for o in observed.undeclared_on_node:
        weak = bool(o.algo and o.algo.weak) or any(s.weak for s in o.extra_algos)
        embedded = o.embedded_in_code
        sev = "high" if (weak or embedded) else "medium"
        what = "Embedded key material in code" if embedded else ("Weak undeclared cryptographic asset" if weak else "Undeclared cryptographic asset")
        reason = "; ".join(dict.fromkeys(x for x in [o.algo.weak_reason if o.algo else "", *[s.weak_reason for s in o.extra_algos if s.weak]] for x in x.split("; ") if x))
        where = f" at {', '.join(o.locations)}" if o.locations else ""
        add(sev, "undeclared", "undeclared", o.node, what, "not in model",
            f"{o.name}: {_label(o.algo)} ({o.kind}{', ' + o.detail if o.detail else ''}){where}",
            reason or "Add it to the model's declared-crypto-assets, or remove it.",
            "PQC-KMS-01" if embedded else "PQC-INV-01")
    for o in observed.extra_protocols:
        weak = (o.version and o.version[0] == "tls" and o.version[1] < 1.2) or (o.kex and o.kex.weak)
        add("high" if weak else "medium", "undeclared", "undeclared", o.rel or o.node,
            "Undeclared protocol endpoint", "not in model",
            f"{o.proto_type.upper()} {o.version_raw} / {_label(o.kex)} / {_label(o.auth)}",
            "Listener or link not described by the model; it may be a legacy or shadow endpoint.", "PQC-TLS-01")
    for o in observed.orphans:
        weak = bool(o.algo and o.algo.weak)
        add("high" if weak else "medium", "orphan", "undeclared", o.ref or o.name,
            "Cryptographic asset with no CALM mapping", "not in model",
            f"{o.name}: {_label(o.algo)} ({o.kind}{', ' + o.detail if o.detail else ''})",
            "Scanner could not map this asset to a node or relationship; triage ownership.", "PQC-INV-01")

    # ---- coverage
    pct = round(100.0 * seen / total, 1) if total else 0.0
    target = declared.coverage_target
    met = (pct >= target) if target is not None else None
    res.coverage = dict(declared_items=total, observed_items=seen, percent=pct, target=target, met=met)
    if met is False:
        add("medium", "coverage", "coverage", "inventory", "Inventory coverage below target",
            f"{target:g}% target (PQC-INV-01)", f"{pct:g}% ({seen}/{total})",
            "Declared items with no matching scan evidence; see the not-observed findings.", "PQC-INV-01")

    # ---- stable ids
    raw.sort(key=lambda r: (SEV_ORDER[r["severity"]], r["kind"], r["location"], r["title"]))
    res.findings = [Finding(id=f"F-{i:03d}", **r) for i, r in enumerate(raw, 1)]

    # ---- quantum exposure
    classes: Dict[str, int] = {"classical": 0, "hybrid": 0, "pqc": 0, "unknown": 0, "not observed": 0}
    hndl_priority, hndl_protected = [], []
    claims = dict(verified=0, contradicted=0, unverified=0)
    for c in declared.connections:
        if c.observe_only:
            continue
        o = observed.protocols.get(c.rel)
        if o and o.kex:
            klass = cls = _kclass(o.kex)
            basis = "observed"
        elif c.key_exchange:
            klass, basis, cls = _kclass(parse_algorithm(c.key_exchange)), "declared only", "not observed"
        else:
            klass, basis, cls = "unknown", "declared only", "not observed"
        classes[cls] += 1
        if c.pqc_status in ("hybrid-pilot", "hybrid", "pqc-only"):
            if basis == "observed":
                claims["verified" if klass in ("hybrid", "pqc") else "contradicted"] += 1
            else:
                claims["unverified"] += 1
        rated = [declared.hndl.get(n) for n in (c.source, c.destination)]
        if "high" in rated:
            row = dict(relationship=c.rel, endpoints=f"{c.source} -> {c.destination}", key_exchange_class=klass, basis=basis,
                       data_nodes=[n for n in (c.source, c.destination) if declared.hndl.get(n) == "high"])
            (hndl_priority if klass == "classical" else hndl_protected).append(row)
    vuln = total_asym = 0
    for o in [*observed.assets.values(), *observed.undeclared_on_node, *observed.orphans]:
        if o.algo and o.algo.cls in ("classical-asym", "hybrid", "pqc"):
            total_asym += 1
            vuln += 1 if o.algo.qvuln else 0
    res.exposure = dict(key_exchange_classes=classes, hybrid_claims=claims, hndl_priority=hndl_priority,
                        hndl_protected=hndl_protected, observed_asymmetric_assets=total_asym,
                        quantum_vulnerable_assets=vuln)

    # ---- summary and verdict
    by_sev = {s: sum(1 for f in res.findings if f.severity == s) for s in SEV_ORDER}
    by_status: Dict[str, int] = {}
    for f in res.findings:
        by_status[f.status] = by_status.get(f.status, 0) + 1
    matched = sum(1 for x in res.comparisons if x["status"] == "same")
    gate = SEV_ORDER.get(fail_on)
    blocking = [f for f in res.findings if gate is not None and SEV_ORDER[f.severity] <= gate and f.status != "coverage"]
    fail = bool(blocking) or met is False
    res.summary = dict(findings=len(res.findings), by_severity=by_sev, by_status=by_status, matched=matched,
                       fail_on=fail_on, verdict="FAIL" if fail else "PASS",
                       reasons=([f"{len(blocking)} finding(s) at or above '{fail_on}'"] if blocking else [])
                               + (["inventory coverage below target"] if met is False else []))
    return res
