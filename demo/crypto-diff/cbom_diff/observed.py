"""Read observed cryptography from a CycloneDX CBOM (cryptographic-asset components).

Scanners tag what they find with CALM identifiers using component properties:
  calm:node-id, calm:relationship-id, calm:asset, calm:observed-by
Untagged certificates, keys and protocols are reported as orphans.
"""
import json
from dataclasses import dataclass, field
from typing import Dict, List, Optional

from .normalize import Algo, observed_version, parse_algorithm

TAG_NODE, TAG_REL, TAG_ASSET, TAG_BY = "calm:node-id", "calm:relationship-id", "calm:asset", "calm:observed-by"


@dataclass
class ObservedAsset:
    ref: str
    name: str
    kind: str                       # algorithm | certificate | key | protocol
    algo: Optional[Algo]            # key algorithm (certificate: subject public key)
    node: Optional[str] = None
    asset: Optional[str] = None
    rel: Optional[str] = None
    observed_by: str = ""
    detail: str = ""                # human-readable extra (subject, key type, ...)
    extra_algos: List[Algo] = field(default_factory=list)   # e.g. certificate signature algorithm
    embedded_in_code: bool = False
    locations: List[str] = field(default_factory=list)
    key_state: str = ""
    # protocol only
    proto_type: str = ""
    version: Optional[tuple] = None
    version_raw: str = ""
    kex: Optional[Algo] = None
    auth: Optional[Algo] = None


@dataclass
class Observed:
    meta: dict
    assets: Dict[tuple, ObservedAsset] = field(default_factory=dict)       # (node, asset) -> asset
    protocols: Dict[str, ObservedAsset] = field(default_factory=dict)      # relationship -> protocol
    undeclared_on_node: List[ObservedAsset] = field(default_factory=list)  # tagged with a node, no declared asset
    extra_protocols: List[ObservedAsset] = field(default_factory=list)     # tagged with node only, or duplicate rel
    orphans: List[ObservedAsset] = field(default_factory=list)             # no CALM tags at all
    component_count: int = 0


def _props(c: dict) -> dict:
    return {p.get("name"): p.get("value") for p in c.get("properties", []) if isinstance(p, dict)}


def _refs(cp: dict):
    """All bom-refs a cryptographic component points to."""
    out = []
    cert = cp.get("certificateProperties") or {}
    for k in ("signatureAlgorithmRef", "subjectPublicKeyRef"):
        if cert.get(k): out.append(cert[k])
    rel = cp.get("relatedCryptoMaterialProperties") or {}
    if rel.get("algorithmRef"): out.append(rel["algorithmRef"])
    pp = cp.get("protocolProperties") or {}
    out.extend(pp.get("cryptoRefArray") or [])
    for cs in pp.get("cipherSuites") or []:
        out.extend(cs.get("algorithms") or [])
    return out


def load_observed(path: str, declared_keys: set) -> Observed:
    bom = json.load(open(path))
    comps = [c for c in bom.get("components", []) if c.get("type") == "cryptographic-asset"]
    by_ref = {c.get("bom-ref"): c for c in comps if c.get("bom-ref")}
    referenced = {r for c in comps for r in _refs(c.get("cryptoProperties", {}))}
    meta_props = _props(bom.get("metadata", {}))
    obs = Observed(meta={"timestamp": bom.get("metadata", {}).get("timestamp", ""),
                         "simulated": str(meta_props.get("toybank:simulated", "")).lower() == "true",
                         "scenario": meta_props.get("toybank:scenario", ""),
                         "spec": bom.get("specVersion", ""), "serial": bom.get("serialNumber", ""),
                         "tool": ", ".join(t.get("name", "") for t in
                                           (bom.get("metadata", {}).get("tools", {}) or {}).get("components", []))},
                   component_count=len(comps))

    def algo_of(ref) -> Optional[Algo]:
        c = by_ref.get(ref)
        if not c:
            return None
        cp = c.get("cryptoProperties", {})
        if cp.get("assetType") == "algorithm":
            ap = cp.get("algorithmProperties", {})
            return parse_algorithm(c.get("name", ""), ap.get("parameterSetIdentifier"), ap.get("curve"),
                                   ap.get("nistQuantumSecurityLevel"))
        if cp.get("assetType") == "related-crypto-material":
            return algo_of((cp.get("relatedCryptoMaterialProperties") or {}).get("algorithmRef"))
        return None

    def primitive(ref) -> str:
        c = by_ref.get(ref) or {}
        return (c.get("cryptoProperties", {}).get("algorithmProperties") or {}).get("primitive", "")

    for c in comps:
        cp = c.get("cryptoProperties", {})
        at = cp.get("assetType")
        p = _props(c)
        node, asset, rel = p.get(TAG_NODE), p.get(TAG_ASSET), p.get(TAG_REL)
        locs = [o.get("location", "") + (f":{o['line']}" if o.get("line") else "")
                for o in (c.get("evidence", {}) or {}).get("occurrences", [])]
        o = ObservedAsset(ref=c.get("bom-ref", ""), name=c.get("name", ""), kind="", algo=None, node=node,
                          asset=asset, rel=rel, observed_by=p.get(TAG_BY, ""), locations=locs)
        if at == "algorithm":
            if not (node and asset):
                continue                       # catalogue entry; reported only through what uses it
            o.kind, o.algo = "algorithm", algo_of(c.get("bom-ref"))
        elif at == "certificate":
            cert = cp.get("certificateProperties", {})
            o.kind = "certificate"
            o.algo = algo_of(cert.get("subjectPublicKeyRef")) or algo_of(cert.get("signatureAlgorithmRef"))
            sig = algo_of(cert.get("signatureAlgorithmRef"))
            o.extra_algos = [sig] if sig else []
            o.detail = f"subject {cert.get('subjectName', '?')}, expires {cert.get('notValidAfter', '?')}"
        elif at == "related-crypto-material":
            rm = cp.get("relatedCryptoMaterialProperties", {})
            o.kind, o.algo, o.key_state = "key", algo_of(c.get("bom-ref")), rm.get("state", "")
            o.detail = f"{rm.get('type', 'key')}" + (f", {rm['size']} bits" if rm.get("size") else "")
            o.embedded_in_code = bool(locs) and rm.get("type") in ("private-key", "secret-key", "key", "password", "credential", "token")
        elif at == "protocol":
            pp = cp.get("protocolProperties", {})
            o.kind, o.proto_type, o.version_raw = "protocol", pp.get("type", ""), pp.get("version", "")
            o.version = observed_version(o.proto_type, o.version_raw)
            refs = list(pp.get("cryptoRefArray") or []) + [a for cs in pp.get("cipherSuites") or [] for a in cs.get("algorithms") or []]
            for r in refs:
                prim, ref_c = primitive(r), by_ref.get(r) or {}
                if prim in ("key-agree", "kem") and o.kex is None:
                    o.kex = algo_of(r)
                elif prim == "signature" and o.auth is None:
                    o.auth = algo_of(r)
                elif ref_c.get("cryptoProperties", {}).get("assetType") == "certificate" and o.auth is None:
                    cert = ref_c["cryptoProperties"].get("certificateProperties", {})
                    o.auth = algo_of(cert.get("subjectPublicKeyRef")) or algo_of(cert.get("signatureAlgorithmRef"))
        else:
            continue
        # classify
        if o.kind == "protocol":
            if rel and rel not in obs.protocols:
                obs.protocols[rel] = o
            elif rel or node:
                obs.extra_protocols.append(o)
            else:
                obs.orphans.append(o)
        elif node and asset and (node, asset) in declared_keys and (node, asset) not in obs.assets:
            obs.assets[(node, asset)] = o
        elif node:
            obs.undeclared_on_node.append(o)
        elif o.ref in referenced:
            continue                           # supporting material for another component
        else:
            obs.orphans.append(o)
    return obs
