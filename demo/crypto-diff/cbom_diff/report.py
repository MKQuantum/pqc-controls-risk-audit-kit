"""Write the diff result as Markdown (for auditors) and JSON (for tooling)."""
import json
from dataclasses import asdict

from .declared import Declared
from .diff import Result, SEV_ORDER
from .observed import Observed

SEV_TITLE = {"high": "High", "medium": "Medium", "low": "Low", "info": "Info"}


def to_json(decl: Declared, obs: Observed, res: Result) -> dict:
    return {"metadata": {"architecture": decl.name, "architecture_version": decl.version,
                         "observed": obs.meta, "coverage_target_percent": decl.coverage_target},
            "summary": res.summary, "coverage": res.coverage,
            "findings": [asdict(f) for f in res.findings],
            "exposure": res.exposure, "comparisons": res.comparisons}


def to_markdown(decl: Declared, obs: Observed, res: Result) -> str:
    s, cov, ex = res.summary, res.coverage, res.exposure
    src = f"{'SIMULATED ' if obs.meta.get('simulated') else ''}CBOM"
    out = [f"# PQC inventory audit: declared vs observed", "",
           f"**Model:** {decl.name} v{decl.version}  ",
           f"**Observed:** {src}, CycloneDX {obs.meta.get('spec')}, taken {obs.meta.get('timestamp')}"
           + (f", scenario `{obs.meta['scenario']}`" if obs.meta.get("scenario") else "") + "  ",
           f"**Control:** PQC-INV-01 (cryptographic inventory), with PQC-TLS-01, PQC-KMS-01, PQC-3P-01 and PQC-HNDL-01 references", ""]
    if obs.meta.get("simulated"):
        out += ["> The observed side is simulated, not scanned. Findings show that the method works; they are not evidence about a real system.", ""]
    out += [f"## Verdict: {s['verdict']}", ""]
    out += [f"- {r}" for r in s["reasons"]] or ["- No blocking findings."]
    tgt = f"{cov['target']:g}%" if cov.get("target") is not None else "none set"
    out += ["", f"- Inventory coverage: **{cov['percent']:g}%** ({cov['observed_items']} of {cov['declared_items']} declared items observed), target {tgt}",
            f"- Matched exactly: {s['matched']} comparison(s)",
            "- Findings: " + ", ".join(f"{s['by_severity'][k]} {SEV_TITLE[k].lower()}" for k in SEV_ORDER), "",
            f"## Findings ({s['findings']})", ""]
    for sev in SEV_ORDER:
        group = [f for f in res.findings if f.severity == sev]
        if not group:
            continue
        out += [f"### {SEV_TITLE[sev]} ({len(group)})", ""]
        for f in group:
            out += [f"**{f.id}** · `{f.location}` · {f.control}  ", f"{f.title}.  ",
                    f"Declared: {f.declared} → Observed: {f.observed}  ", f"{f.note}", ""]
    c = ex["key_exchange_classes"]
    out += ["## Quantum exposure (migration priority, not drift)", "",
            f"- Key exchange across {sum(c.values())} connections: {c['classical']} classical, {c['hybrid']} hybrid, {c['pqc']} post-quantum, "
            f"{c['not observed']} not observed",
            f"- Hybrid/PQC claims in the model: {ex['hybrid_claims']['verified']} verified, {ex['hybrid_claims']['contradicted']} contradicted, "
            f"{ex['hybrid_claims']['unverified']} unverified",
            f"- Observed asymmetric assets: {ex['quantum_vulnerable_assets']} of {ex['observed_asymmetric_assets']} are quantum-vulnerable", ""]
    if ex["hndl_priority"]:
        out += ["**Harvest-now-decrypt-later priority** (high-HNDL data crossing a classical key exchange):", ""]
        out += [f"- `{r['relationship']}` ({r['endpoints']}), {r['basis']}" for r in ex["hndl_priority"]]
        out += [""]
    if ex["hndl_protected"]:
        out += ["High-HNDL links already on hybrid/PQC key exchange: " + ", ".join(f"`{r['relationship']}`" for r in ex["hndl_protected"]), ""]
    out += ["## Method and limits", "",
            "- Declared values come from the CALM model (`declared-crypto-assets` and the `pqc-transport` control on each connection).",
            "- Observed values come from CBOM `cryptographic-asset` components tagged with `calm:node-id`, `calm:relationship-id` and `calm:asset`.",
            "- Untagged certificates, keys and protocols are reported as orphans; plain algorithm entries are catalogue data and are not reported on their own.",
            "- Observer links (scanner probes) are excluded from coverage. Severity rules: weaker than declared, weak crypto, embedded keys = high; undeclared or orphan assets = medium; coverage gaps = low or medium; stronger than declared = info.",
            "- A clean result means the model and the scan agree. It does not prove the scan found everything."]
    return "\n".join(out) + "\n"
