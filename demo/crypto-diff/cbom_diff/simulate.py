"""Simulate scanner output as a CycloneDX 1.6 CBOM, derived from the CALM model plus deliberate drift.

This stands in for real discovery (code scan, TLS probe, key-store export) until the toy bank is deployed.
The CBOM is marked simulated (metadata property toybank:simulated=true) and the scenario is explicit below,
so every finding the diff reports can be traced to a line in this file.
"""
import json
import re
import uuid
from typing import Dict, List, Optional

from .declared import Declared, load_declared
from .normalize import parse_algorithm

SCENARIO_NAME = "default-v1"

# Declared items the scanners did not cover.
NOT_OBSERVED_ASSETS = {("ci-cd-pipeline", "artifact-signing-key"), ("records-archive", "archive-integrity-signature"),
                       ("internal-ca", "issuing-ca")}
NOT_OBSERVED_RELS = {"conn-identity-kycvendor", "conn-payments-network",      # third-party operated: not scannable
                     "conn-kms-cbom", "conn-cbom-vault", "conn-siem-vault", "conn-cicd-vault"}  # evidence plane not scanned
# Observed differs from declared.
ASSET_OVERRIDES = {("identity-service", "jwt-signing-key"): "RSA-2048",     # verifiers hard-code RS256 in one service
                   ("internal-ca", "root-ca"): "RSA-2048",                  # root is weaker than documented
                   ("kms", "wrapping-keys"): "RSA-3072"}                    # stronger than documented
REL_OVERRIDES = {"conn-gateway-identity": {"version": "1.2"},               # TLS downgrade on an internal hop
                 "conn-gateway-ledger": {"kex": "X25519MLKEM768"},          # hybrid enabled, model not updated
                 "conn-reporting-archive": {"kex": "mlkem768x25519-sha256"}}  # hybrid SSH enabled, model not updated


def _observed_name(text: str) -> str:
    m = re.search(r"RSA-\d+", text)
    if m: return m.group(0)
    for tok in ("X25519MLKEM768", "mlkem768x25519-sha256", "curve25519-sha256"):
        if tok.lower() in text.lower(): return tok
    return re.sub(r"\s*\(.*?\)", "", text).strip()


def _classical_level(a):
    if a.family == "RSA":
        return {1024: 80, 2048: 112, 3072: 128, 4096: 152}.get(a.bits)
    if a.family in ("ECDSA", "ECDH", "X25519", "X25519+ML-KEM"): return 128
    if a.family == "AES": return a.bits
    return None


def _slug(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


class _Bom:
    def __init__(self):
        self.components: Dict[str, dict] = {}

    def algorithm(self, label: str, primitive: str, tags: Optional[dict] = None) -> str:
        a = parse_algorithm(label)
        ref = f"alg:{_slug(label)}:{primitive}" + (f":{_slug(tags['calm:node-id'] + '-' + tags['calm:asset'])}" if tags else "")
        if ref in self.components:
            return ref
        ap: dict = {"primitive": primitive}
        if a.family == "RSA" and a.param: ap["parameterSetIdentifier"] = a.param
        if a.family == "AES" and a.param: ap["parameterSetIdentifier"] = a.param; ap["mode"] = "gcm"
        if a.family == "X25519+ML-KEM": ap["parameterSetIdentifier"] = a.param
        curve = {"P-256": "secp256r1", "X25519": "curve25519"}.get(a.param) if a.family in ("ECDSA", "ECDH") else ("curve25519" if a.family in ("X25519", "X25519+ML-KEM") else None)
        if a.family == "X25519": curve = "curve25519"
        if curve: ap["curve"] = curve
        lvl = _classical_level(a)
        if lvl: ap["classicalSecurityLevel"] = lvl
        ap["nistQuantumSecurityLevel"] = {"classical-asym": 0, "hybrid": 3, "pqc": 3, "symmetric": 5 if (a.bits or 0) >= 256 else 1}.get(a.cls, 0)
        ap["cryptoFunctions"] = {"signature": ["sign", "verify"], "kem": ["encapsulate", "decapsulate"], "key-agree": ["keyderive"],
                                 "pke": ["encrypt", "decrypt"], "ae": ["encrypt", "decrypt"]}.get(primitive, ["other"])
        comp = {"type": "cryptographic-asset", "bom-ref": ref, "name": label,
                "cryptoProperties": {"assetType": "algorithm", "algorithmProperties": ap}}
        if tags:
            comp["properties"] = [{"name": k, "value": v} for k, v in tags.items()]
        self.components[ref] = comp
        return ref

    def add(self, comp: dict):
        self.components[comp["bom-ref"]] = comp


def _tags(node=None, asset=None, rel=None, by=None) -> List[dict]:
    t = [("calm:node-id", node), ("calm:asset", asset), ("calm:relationship-id", rel), ("calm:observed-by", by)]
    return [{"name": k, "value": v} for k, v in t if v]


def _key_component(bom, ref, name, kind, alg_ref, label, tags, node, locations=None, size=None):
    a = parse_algorithm(label)
    rm = {"type": kind, "id": ref, "state": "active", "algorithmRef": alg_ref, "size": size or a.bits or 256, "format": "DER"}
    if node in ("kms", "internal-ca"):
        rm["securedBy"] = {"mechanism": "HSM"}
    comp = {"type": "cryptographic-asset", "bom-ref": ref, "name": name, "properties": tags,
            "cryptoProperties": {"assetType": "related-crypto-material", "relatedCryptoMaterialProperties": rm}}
    if locations:
        comp["evidence"] = {"occurrences": locations}
    bom.add(comp)


def _cert_components(bom, ref, name, key_label, sig_label, subject, tags, years=1):
    key_alg = bom.algorithm(key_label, "signature")
    sig_alg = bom.algorithm(sig_label, "signature")
    pub = f"{ref}:pub"
    bom.add({"type": "cryptographic-asset", "bom-ref": pub, "name": f"{name} public key",
             "cryptoProperties": {"assetType": "related-crypto-material", "relatedCryptoMaterialProperties":
                                  {"type": "public-key", "algorithmRef": key_alg, "size": parse_algorithm(key_label).bits or 256, "format": "DER"}}})
    bom.add({"type": "cryptographic-asset", "bom-ref": ref, "name": name, "properties": tags,
             "cryptoProperties": {"assetType": "certificate", "certificateProperties": {
                 "subjectName": subject, "issuerName": "CN=Toy Bank Internal CA",
                 "notValidBefore": "2026-01-15T00:00:00Z", "notValidAfter": f"{2026 + years}-01-15T00:00:00Z",
                 "signatureAlgorithmRef": sig_alg, "subjectPublicKeyRef": pub, "certificateFormat": "X.509"}}})


def simulate(architecture_path: str, timestamp: str = "2026-12-05T00:00:00Z", scenario: str = "default") -> dict:
    """scenario 'default': deliberate drift (see constants above). 'faithful': observed == declared, a no-finding baseline."""
    if scenario not in ("default", "faithful"):
        raise ValueError(f"unknown scenario {scenario!r}")
    faithful = scenario == "faithful"
    not_obs_assets = set() if faithful else NOT_OBSERVED_ASSETS
    not_obs_rels = set() if faithful else NOT_OBSERVED_RELS
    asset_over = {} if faithful else ASSET_OVERRIDES
    rel_over = {} if faithful else REL_OVERRIDES
    d: Declared = load_declared(architecture_path)
    bom = _Bom()

    # ---- node assets
    for a in d.assets:
        key = (a.node, a.asset)
        if key in not_obs_assets:
            continue
        label = _observed_name(asset_over.get(key, a.algorithm))
        tags = _tags(a.node, a.asset, by="key-store-export" if a.node in ("kms", "internal-ca") else "config-scan")
        ref = f"asset:{a.node}:{a.asset}"
        if a.type == "certificate":
            _cert_components(bom, ref, a.asset, label, label, f"CN={a.node}.toybank.example", tags,
                             years=10 if a.asset.startswith("root") else 1)
        elif a.type == "key-exchange":
            bom.algorithm(label, "kem" if parse_algorithm(label).cls == "hybrid" else "key-agree",
                          tags={"calm:node-id": a.node, "calm:asset": a.asset, "calm:observed-by": "tls-probe"})
        elif a.type in ("signing-key", "key-wrapping"):
            prim = "pke" if a.type == "key-wrapping" else "signature"
            _key_component(bom, ref, a.asset, "private-key", bom.algorithm(label, prim), label, tags, a.node)
        else:  # data-key, key-encryption-key
            _key_component(bom, ref, a.asset, "secret-key", bom.algorithm(label, "ae"), label, tags, a.node, size=256)

    # ---- connections
    for c in d.connections:
        if c.observe_only or c.rel in not_obs_rels:
            continue
        ov = rel_over.get(c.rel, {})
        ssh = c.version and c.version.upper().startswith("SSH")
        ver = ov.get("version") or ("2.0" if ssh else re.sub(r"[^0-9.]", "", c.version or ""))
        kex = _observed_name(ov.get("kex") or c.key_exchange or "")
        auth = _observed_name(c.authentication or "") if c.authentication else ""
        refs = [bom.algorithm(kex, "kem" if parse_algorithm(kex).cls == "hybrid" else "key-agree")]
        if auth:
            refs.append(bom.algorithm(auth, "signature"))
        by = "tls-probe" if c.rel == "conn-web-gateway" else "config-scan"
        bom.add({"type": "cryptographic-asset", "bom-ref": f"proto:{c.rel}", "name": f"{c.rel} ({c.protocol})",
                 "properties": _tags(rel=c.rel, by=by),
                 "cryptoProperties": {"assetType": "protocol", "protocolProperties": {
                     "type": "ssh" if ssh else "tls", "version": ver, "cryptoRefArray": refs}}})

    # ---- things the model does not know about
    extras = not faithful
    if extras:
        legacy_refs = [bom.algorithm("ECDHE-P256", "key-agree"), bom.algorithm("RSA-2048", "signature")]
        bom.add({"type": "cryptographic-asset", "bom-ref": "proto:api-gateway:legacy-8443", "name": "api-gateway legacy listener :8443",
                 "properties": _tags(node="api-gateway", by="tls-probe"),
                 "cryptoProperties": {"assetType": "protocol", "protocolProperties": {"type": "tls", "version": "1.2", "cryptoRefArray": legacy_refs}}})
        rsa = bom.algorithm("RSA-2048", "signature")
        _key_component(bom, "key:core-ledger:hardcoded", "hard-coded export signing key", "private-key", rsa, "RSA-2048",
                       _tags(node="core-ledger", by="code-scan"), "core-ledger",
                       locations=[{"location": "src/ledger/legacy/export.py", "line": 42, "additionalContext": "PEM block in source"}])
        _cert_components(bom, "cert:regulatory-reporting:legacy", "legacy-reporting-cert", "RSA-1024", "SHA1withRSA-1024",
                         "CN=legacy-reporting.toybank.example", _tags(node="regulatory-reporting", by="tls-probe"))
        _cert_components(bom, "cert:unmapped:report-sandbox", "unmapped-host-cert", "ECDSA-P256", "ECDSA-P256",
                         "CN=report-sandbox.toybank.example", [{"name": "calm:observed-by", "value": "tls-probe"}])


    comps = [bom.components[k] for k in sorted(bom.components)]
    return {"bomFormat": "CycloneDX", "specVersion": "1.6",
            "serialNumber": "urn:uuid:" + str(uuid.uuid5(uuid.NAMESPACE_URL, f"toybank-cbom-sim/{scenario}/{SCENARIO_NAME}/{d.name}/{d.version}")),
            "version": 1,
            "metadata": {"timestamp": timestamp,
                         "tools": {"components": [{"type": "application", "name": "toybank-cbom-simulator", "version": "0.1.0"}]},
                         "component": {"type": "application", "bom-ref": "toy-bank", "name": d.name, "version": d.version},
                         "properties": [{"name": "toybank:simulated", "value": "true"}, {"name": "toybank:scenario", "value": SCENARIO_NAME if not faithful else "faithful-v1"}]},
            "components": comps}


def write(architecture_path: str, out_path: str, timestamp: str = "2026-12-05T00:00:00Z", scenario: str = "default") -> dict:
    bom = simulate(architecture_path, timestamp, scenario)
    with open(out_path, "w") as f:
        json.dump(bom, f, indent=2); f.write("\n")
    return bom
