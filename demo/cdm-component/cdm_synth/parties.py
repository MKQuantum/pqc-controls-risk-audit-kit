import random
from .identifiers import fake_lei

# Fictional institutions. Names are invented; LEIs are synthetic (see identifiers.py).
COUNTERPARTIES = [
    "Toy Bank N.A.", "Northwind Capital Markets", "Contoso Securities", "Fabrikam Treasury Partners",
    "Tailspin Clearing Ltd", "Wingtip Asset Management", "Adventure Works Pension Fund", "Litware Dealer Bank",
]
ISSUERS = ["Republic of Contoso (synthetic)", "Fabrikam Agency Funding (synthetic)"]
HOME = "Toy Bank N.A."


def make_parties(rng: random.Random):
    """Return {name: {name, lei, key}}; includes counterparties and bond issuers."""
    out = {}
    for i, n in enumerate(COUNTERPARTIES + ISSUERS):
        out[n] = {"name": n, "lei": fake_lei(rng), "key": f"party{i}"}
    return out


def party_json(p):
    return {"@key:external": p["key"], "name": {"@data": p["name"]},
            "partyId": [{"identifier": {"@data": p["lei"]}, "identifierType": "LEI"}]}
