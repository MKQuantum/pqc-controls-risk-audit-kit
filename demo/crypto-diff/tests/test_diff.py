import copy, json, pathlib, tempfile

from cbom_diff.cli import main
from cbom_diff.declared import load_declared
from cbom_diff.diff import run_diff
from cbom_diff.observed import load_observed
from cbom_diff.simulate import simulate

ARCH = str(pathlib.Path(__file__).resolve().parents[2] / "architectures" / "toy-bank.architecture.json")


def _run(bom: dict, fail_on="high"):
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f:
        json.dump(bom, f)
    d = load_declared(ARCH)
    o = load_observed(f.name, {(a.node, a.asset) for a in d.assets})
    return run_diff(d, o, fail_on)


def test_faithful_baseline_has_no_findings():
    r = _run(simulate(ARCH, scenario="faithful"))
    assert r.findings == [], [(f.location, f.title) for f in r.findings]
    assert r.coverage["percent"] == 100.0 and r.summary["verdict"] == "PASS"


def test_default_scenario_findings():
    r = _run(simulate(ARCH))
    got = {(f.location, f.status, f.severity) for f in r.findings}
    expected = {
        ("internal-ca/root-ca", "mismatch", "high"),
        ("conn-gateway-identity", "mismatch", "high"),
        ("core-ledger", "undeclared", "high"),
        ("regulatory-reporting", "undeclared", "high"),
        ("api-gateway", "undeclared", "medium"),
        ("cert:unmapped:report-sandbox", "orphan", "medium"),
        ("inventory", "coverage", "medium"),
        ("kms/wrapping-keys", "drift-stronger", "info"),
        ("conn-gateway-ledger", "drift-stronger", "info"),
        ("conn-reporting-archive", "drift-stronger", "info"),
        ("identity-service/jwt-signing-key", "drift-different", "low"),
        ("conn-payments-network", "not-observed", "low"),
    }
    assert expected <= got, expected - got
    assert r.summary["verdict"] == "FAIL" and r.coverage["percent"] == 75.0 and r.coverage["met"] is False
    assert r.summary["by_severity"]["high"] == 4


def test_hndl_priority_and_claims():
    r = _run(simulate(ARCH))
    assert {x["relationship"] for x in r.exposure["hndl_priority"]} == {"conn-trade-cdmstore", "conn-reporting-cdmstore", "conn-ledger-archive"}
    assert [x["relationship"] for x in r.exposure["hndl_protected"]] == ["conn-reporting-archive"]
    assert r.exposure["hybrid_claims"] == {"verified": 1, "contradicted": 0, "unverified": 0}
    assert sum(r.exposure["key_exchange_classes"].values()) == 25


def test_broken_hybrid_claim_is_high():
    bom = simulate(ARCH, scenario="faithful")
    for c in bom["components"]:
        if c["bom-ref"] == "proto:conn-web-gateway":
            c["cryptoProperties"]["protocolProperties"]["cryptoRefArray"][0] = "alg:ecdhe-p256:key-agree"
    r = _run(bom)
    hit = [f for f in r.findings if f.location == "conn-web-gateway"]
    assert hit and hit[0].severity == "high" and "hybrid-pilot" in hit[0].note
    assert r.exposure["hybrid_claims"]["contradicted"] == 1


def test_weak_observed_is_high_even_when_declared_weak():
    bom = simulate(ARCH, scenario="faithful")
    for c in bom["components"]:           # observed SHA-1 signature on the edge certificate chain
        if c["bom-ref"] == "asset:api-gateway:edge-tls-certificate":
            c["cryptoProperties"]["certificateProperties"]["signatureAlgorithmRef"] = "alg:sha1withrsa-1024:signature"
    bom["components"].append({"type": "cryptographic-asset", "bom-ref": "alg:sha1withrsa-1024:signature", "name": "SHA1withRSA-1024",
        "cryptoProperties": {"assetType": "algorithm", "algorithmProperties": {"primitive": "signature", "parameterSetIdentifier": "1024"}}})
    r = _run(bom)
    assert any(f.status == "weak" and f.severity == "high" and f.location == "api-gateway/edge-tls-certificate" for f in r.findings)


def test_cli_exit_codes():
    with tempfile.TemporaryDirectory() as t:
        cbom = f"{t}/c.json"
        assert main(["simulate", "--architecture", ARCH, "--out", cbom]) == 0
        assert main(["diff", "--architecture", ARCH, "--cbom", cbom, "--out-dir", t]) == 1
        assert main(["diff", "--architecture", ARCH, "--cbom", cbom, "--out-dir", t, "--fail-on", "never"]) == 0
        assert main(["diff", "--architecture", ARCH, "--cbom", f"{t}/missing.json", "--out-dir", t]) == 2
        main(["simulate", "--architecture", ARCH, "--out", cbom, "--scenario", "faithful"])
        assert main(["diff", "--architecture", ARCH, "--cbom", cbom, "--out-dir", t]) == 0


def test_simulated_cbom_is_schema_valid():
    try:
        from cyclonedx.schema import SchemaVersion
        from cyclonedx.validation.json import JsonStrictValidator
    except ImportError:
        return  # optional dependency
    for sc in ("default", "faithful"):
        assert JsonStrictValidator(SchemaVersion.V1_6).validate_str(json.dumps(simulate(ARCH, scenario=sc))) is None
