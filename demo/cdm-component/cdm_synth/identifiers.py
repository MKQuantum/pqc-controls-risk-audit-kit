"""Synthetic identifiers: clearly fake, but syntactically valid so CDM tooling accepts them."""
import random, string

_ALNUM = string.digits + string.ascii_uppercase


def _mod97_check(body: str) -> str:
    """ISO 7064 MOD 97-10 check digits for an LEI body (18 chars)."""
    digits = "".join(str(int(c, 36)) for c in body + "00")
    return f"{98 - int(digits) % 97:02d}"


def fake_lei(rng: random.Random) -> str:
    """LEI-shaped id (20 chars, valid check digits). Prefix TOYB00 marks it synthetic; not in GLEIF."""
    body = "TOYB00" + "".join(rng.choice(_ALNUM) for _ in range(12))
    return body + _mod97_check(body)


def fake_isin(rng: random.Random) -> str:
    """ISIN-shaped id (valid Luhn check digit). Country code XX marks it synthetic."""
    body = "XX" + "".join(rng.choice(_ALNUM) for _ in range(9))
    digits = "".join(str(int(c, 36)) for c in body)
    total, dbl = 0, True
    for ch in reversed(digits):
        n = int(ch)
        if dbl:
            n *= 2
            n = n - 9 if n > 9 else n
        total += n
        dbl = not dbl
    return body + str((10 - total % 10) % 10)


def fake_uti(lei: str, n: int) -> str:
    """UTI = issuer LEI + up to 32 chars. Suffix starts with TOY so it is recognisable."""
    return f"{lei}TOY{n:010d}"
