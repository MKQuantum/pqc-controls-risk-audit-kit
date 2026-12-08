"""Normalize cryptographic algorithm names so declared (CALM) and observed (CBOM) values can be compared.

Declared values are free text ("ECDSA-P256 (internal CA)", "ssh-rsa host key (RSA-2048)").
Observed values come from CBOM algorithm components (name, parameterSetIdentifier, curve, nistQuantumSecurityLevel).
"""
import re
from dataclasses import dataclass
from typing import Optional

# Classes, weakest to strongest, for asymmetric / key-establishment algorithms.
RANK = {"weak": 0, "classical-asym": 1, "hybrid": 2, "pqc": 3}


@dataclass(frozen=True)
class Algo:
    raw: str
    family: str                 # RSA, ECDSA, ECDH, X25519, DH, ML-KEM, ML-DSA, SLH-DSA, X25519+ML-KEM, AES, HASH, ... UNKNOWN
    param: Optional[str] = None  # '2048', 'P-256', '768', '256'
    cls: str = "unknown"        # classical-asym | hybrid | pqc | symmetric | hash | unknown
    bits: Optional[int] = None  # comparable size (RSA modulus, EC field, AES key)
    weak: bool = False
    weak_reason: str = ""
    qvuln: Optional[bool] = None  # quantum-vulnerable (asymmetric only)

    @property
    def label(self) -> str:
        if self.family == "UNKNOWN":
            return self.raw
        return f"{self.family}-{self.param.replace('P-', 'P')}" if self.param else self.family

    @property
    def rank(self) -> Optional[int]:
        if self.cls not in ("classical-asym", "hybrid", "pqc"):
            return None
        return RANK["weak"] if self.weak else RANK[self.cls]


_CURVES = {"256": "P-256", "384": "P-384", "521": "P-521"}
_EC_BITS = {"P-256": 256, "P-384": 384, "P-521": 521, "X25519": 253, "X448": 448}


def _curve(text: str) -> Optional[str]:
    t = text.lower()
    if re.search(r"secp256r1|prime256v1|p-?256", t): return "P-256"
    if re.search(r"secp384r1|p-?384", t): return "P-384"
    if re.search(r"secp521r1|p-?521", t): return "P-521"
    if re.search(r"x25519|curve25519", t): return "X25519"
    if re.search(r"x448|curve448", t): return "X448"
    return None


def parse_algorithm(name: str, param: Optional[str] = None, curve: Optional[str] = None,
                    nist_qsl: Optional[int] = None) -> Algo:
    raw = (name or "").strip()
    t = " ".join(x for x in (raw, param or "", curve or "") if x).lower()
    weak, reasons = False, []
    if re.search(r"sha-?1(?!\d)|sha1with|md5|\brc4\b|\b3?des\b|3des", t):
        weak = True
        reasons.append("deprecated primitive (SHA-1/MD5/DES/RC4)")
    reason = "; ".join(reasons)

    def done(family, param, cls, bits=None, qvuln=None):
        w, rs = weak, list(reasons)
        if cls in ("classical-asym",) and family in ("RSA", "DH") and bits and bits < 2048:
            w = True
            rs.append(f"{family} modulus below 2048 bits")
        r = "; ".join(rs)
        if nist_qsl is not None and cls in ("classical-asym", "hybrid", "pqc"):
            qvuln = (nist_qsl == 0) if cls == "classical-asym" else qvuln
        return Algo(raw, family, param, cls, bits, w, r, qvuln)

    # hybrid key establishment: X25519MLKEM768, mlkem768x25519-sha256, SecP256r1MLKEM768 ...
    m = re.search(r"(?:x25519|x448|secp256r1|secp384r1)\s*-?ml-?kem-?(\d{3,4})|ml-?kem-?(\d{3,4})\s*-?x25519", t)
    if m:
        size = m.group(1) or m.group(2)
        return done("X25519+ML-KEM", size, "hybrid", int(size), qvuln=False)
    m = re.search(r"ml-?kem-?(\d{3,4})|kyber-?(\d{3,4})", t)
    if m:
        size = m.group(1) or m.group(2)
        return done("ML-KEM", size, "pqc", int(size), qvuln=False)
    m = re.search(r"ml-?dsa-?(\d{2,3})|dilithium-?(\d)", t)
    if m:
        return done("ML-DSA", m.group(1) or m.group(2), "pqc", None, qvuln=False)
    if re.search(r"slh-?dsa|sphincs", t):
        return done("SLH-DSA", None, "pqc", None, qvuln=False)
    m = re.search(r"rsa[-_ ]?(\d{3,5})", t)
    if m:
        return done("RSA", m.group(1), "classical-asym", int(m.group(1)), qvuln=True)
    if re.search(r"\brsa\b|rs256|ps256|rsa-?pss|sha\d*with-?rsa|ssh-rsa", t):
        bits = int(param) if param and param.isdigit() else None
        return done("RSA", param if bits else None, "classical-asym", bits, qvuln=True)
    m = re.search(r"ffdhe(\d{4})|\bdh[-_ ]?(\d{4})", t)
    if m:
        b = int(m.group(1) or m.group(2))
        return done("DH", str(b), "classical-asym", b, qvuln=True)
    c = _curve(t)
    if re.search(r"ecdsa|es256|es384|ed25519|eddsa", t):
        if "ed25519" in t or "eddsa" in t:
            return done("EdDSA", "Ed25519", "classical-asym", 253, qvuln=True)
        cc = c or (_CURVES.get(re.search(r"es(256|384)", t).group(1)) if re.search(r"es(256|384)", t) else None)
        return done("ECDSA", cc, "classical-asym", _EC_BITS.get(cc), qvuln=True)
    if re.search(r"x25519|curve25519", t):
        return done("X25519", None, "classical-asym", 253, qvuln=True)
    if "x448" in t:
        return done("X448", None, "classical-asym", 448, qvuln=True)
    if re.search(r"ecdh|key-agree|diffie", t) or (c and "ecdsa" not in t):
        return done("ECDH", c, "classical-asym", _EC_BITS.get(c), qvuln=True)
    m = re.search(r"aes[-_ ]?(128|192|256)", t)
    if m:
        return done("AES", m.group(1), "symmetric", int(m.group(1)))
    if re.search(r"sha-?1(?!\d)|sha-?(224|256|384|512)|sha3|md5", t):
        return done("HASH", None, "hash")
    return Algo(raw, "UNKNOWN", None, "unknown", None, weak, reason, None)


def clean_declared(text: Optional[str]) -> Optional[str]:
    """Return the comparable part of a declared string, or None when it is not a real algorithm value."""
    if not text:
        return None
    s = text.strip()
    if s.lower() in ("n/a", "none", "") or s.lower().startswith("probe"):
        return None
    return s


def compare_algorithms(declared: Algo, observed: Algo):
    """Return (relation, detail). Relations: same, weaker, stronger, different, unparseable."""
    if declared.family == "UNKNOWN" or observed.family == "UNKNOWN":
        return "unparseable", "algorithm name not recognised"
    if declared.family == observed.family and declared.param == observed.param:
        return "same", ""
    if declared.cls in ("symmetric", "hash") or observed.cls in ("symmetric", "hash"):
        if declared.family == observed.family and declared.bits and observed.bits:
            if observed.bits < declared.bits:
                return "weaker", f"{observed.label} is smaller than {declared.label}"
            if observed.bits > declared.bits:
                return "stronger", f"{observed.label} is larger than {declared.label}"
        return "different", f"{declared.label} vs {observed.label}"
    dr, orr = declared.rank, observed.rank
    if orr is not None and dr is not None and orr != dr:
        if orr < dr:
            why = observed.weak_reason or {0: "weak", 1: "classical only", 2: "hybrid", 3: "post-quantum"}[orr]
            return "weaker", f"observed {observed.label} ({why}) offers less protection than declared {declared.label}"
        return "stronger", f"observed {observed.label} offers more protection than declared {declared.label}"
    if declared.family == observed.family and declared.bits and observed.bits:
        if observed.bits < declared.bits:
            return "weaker", f"{observed.label} is smaller than declared {declared.label}"
        if observed.bits > declared.bits:
            return "stronger", f"{observed.label} is larger than declared {declared.label}"
    return "different", f"declared {declared.label}, observed {observed.label} (same protection class)"


def parse_version(text: Optional[str]):
    """('tls', 1.3) / ('ssh', 2.0) / None."""
    if not text:
        return None
    t = text.lower()
    m = re.search(r"(?:tls|ssl)?v?\s*(\d\.\d)", t)
    if "ssh" in t:
        m2 = re.search(r"(\d(?:\.\d)?)", t)
        return ("ssh", float(m2.group(1))) if m2 else ("ssh", 2.0)
    if m:
        return ("tls", float(m.group(1)))
    return None


def observed_version(proto_type: Optional[str], version: Optional[str]):
    """Normalize a CBOM protocol (type 'tls'/'ssh', version '1.3'/'2.0') to the same tuple as parse_version."""
    if not proto_type or not version:
        return None
    m = re.search(r"(\d(?:\.\d)?)", version)
    return (proto_type.lower(), float(m.group(1))) if m else None
