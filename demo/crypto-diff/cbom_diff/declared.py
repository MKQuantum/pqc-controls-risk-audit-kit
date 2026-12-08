"""Read the declared cryptography from a CALM architecture (see the toy bank model)."""
import json
from dataclasses import dataclass, field
from typing import Dict, List, Optional

from .normalize import clean_declared


@dataclass
class DeclaredAsset:
    node: str
    asset: str
    type: str
    algorithm: str


@dataclass
class DeclaredConnection:
    rel: str
    source: str
    destination: str
    protocol: str
    version: Optional[str]
    key_exchange: Optional[str]      # None when not comparable (probe / n/a)
    authentication: Optional[str]
    pqc_status: str
    observe_only: bool               # scanner probe links: they observe, they are not subjects of observation


@dataclass
class Declared:
    name: str
    version: str
    assets: List[DeclaredAsset] = field(default_factory=list)
    connections: List[DeclaredConnection] = field(default_factory=list)
    node_names: Dict[str, str] = field(default_factory=dict)
    hndl: Dict[str, str] = field(default_factory=dict)       # node -> hndl-risk-rating
    third_party: Dict[str, str] = field(default_factory=dict)  # node -> attestation status
    coverage_target: Optional[float] = None


def _cfg(controls: dict, key: str, slug_prefix: str = ""):
    reqs = (controls or {}).get(key, {}).get("requirements", [])
    return reqs[0]["config"] if reqs else None


def load_declared(path: str) -> Declared:
    arch = json.load(open(path))
    meta = arch.get("metadata", {})
    d = Declared(meta.get("name", "architecture"), str(meta.get("version", "")))
    inv = _cfg(arch.get("controls"), "pqc-crypto-inventory")
    if inv:
        d.coverage_target = inv.get("coverage-target-percent")
    for n in arch.get("nodes", []):
        d.node_names[n["unique-id"]] = n.get("name", n["unique-id"])
        for a in (n.get("metadata") or {}).get("declared-crypto-assets", []):
            d.assets.append(DeclaredAsset(n["unique-id"], a["asset"], a.get("type", ""), a["algorithm"]))
        h = _cfg(n.get("controls"), "pqc-data-exposure")
        if h:
            d.hndl[n["unique-id"]] = h.get("hndl-risk-rating", "")
        t = _cfg(n.get("controls"), "pqc-third-party")
        if t:
            d.third_party[n["unique-id"]] = t.get("crypto-attestation-status", "")
    for r in arch.get("relationships", []):
        conn = r.get("relationship-type", {}).get("connects")
        c = _cfg(r.get("controls"), "pqc-transport")
        if not conn or not c:
            continue
        kex_raw = c.get("key-exchange")
        d.connections.append(DeclaredConnection(
            rel=r["unique-id"], source=conn["source"]["node"], destination=conn["destination"]["node"],
            protocol=r.get("protocol", ""), version=c.get("protocol-version"),
            key_exchange=clean_declared(kex_raw), authentication=clean_declared(c.get("authentication")),
            pqc_status=c.get("pqc-status", ""),
            observe_only=bool(kex_raw and kex_raw.lower().startswith("probe"))))
    return d
