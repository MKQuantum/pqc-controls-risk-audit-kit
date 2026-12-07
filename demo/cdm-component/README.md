# CDM component: synthetic trade generator

Generates synthetic FINOS CDM trades for the toy bank. It is the data source for the CALM model's
`treasury-trade-capture` service and `cdm-trade-store` database. Everything is fictional.

Built on the official `finos-cdm` Python distribution (7.12.0). Every trade is deserialized and run through
`validate_model()` (cardinality and Rune conditions) before it is written. The generator refuses to emit an invalid trade.

## Use

```bash
python3 -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt            # finos-cdm==7.12.0, Python 3.11+
python -m cdm_synth.generate --count 50 --seed 42 --out out
python -m cdm_synth.validate out/trades out/trades.ndjson
python tests/smoke.py                       # determinism + validity (about 30 s)
```

Output: one `TradeState` JSON per trade in `out/trades/`, the same trades in `out/trades.ndjson`
(one per line, for loading into a store), and `out/manifest.json` (UTI, product, dates, notional, parties, SHA-256).
`samples/` holds 40 trades generated with seed 42. Same seed, same output.

## What it generates

| Product | CDM shape | Notes |
|---|---|---|
| Fixed-rate repo | `InterestRatePayout` (fixed) plus collateral `AssetPayout` on a bond | Terms 1 day to 6 months; cash = nominal x price x (1 - haircut) |
| Deliverable FX forward | `SettlementPayout` with forward points | EUR/USD, GBP/USD, USD/CHF; 1 week to 1 year |

Toy Bank N.A. is a counterparty on every trade. Parties, LEIs (prefix `TOYB00`, valid check digits, not in GLEIF),
ISINs (country code `XX`, valid check digit) and UTIs are synthetic.

## How it fits the CALM model

- `treasury-trade-capture` produces these `TradeState` documents.
- `cdm-trade-store` holds them. In the CALM model it is rated HNDL **high** (15-year confidentiality lifetime).
- `regulatory-reporting` reads them.
- `manifest.json` carries `years_to_maturity` and SHA-256 per trade, which an auditor can use to relate data lifetime to the HNDL control and to check integrity.

## Where this differs from the CDM sample files

The sample JSON in the CDM repo is for Java function tests and does not pass full 7.12.0 validation. Changes made so it does:

- `partyId` (LEI) added to every party.
- Collateral security carries `assetType`, `securityType` and an `Issuer` party role. The model requires `productPartyRole` on the collateral product; it is set to `Party1` as a placeholder.
- Haircut is expressed as `haircutPercentage` (0.01). The sample's `marginPercentage: 0.99` violates the model, which requires margin of at least 1.
- Asset payout has settlement centres, and eligible collateral has criteria and `isIncluded`.
- Repo settlement dates reference `adjustedDate`, since the Python runtime only binds date references to date values.
- FX derived quantity is computed with decimal arithmetic, because CDM requires it to equal quantity x price exactly.

## Known gaps

- **No interest rate swap yet.** I built a fixed/floating swap but the Python runtime hit a recursion error resolving its references, and I stopped there. It matters for the audit because swaps give long-dated trades; today the longest tenor is 1 year, so long-lived exposure is not yet represented.
- **Trades only.** No `BusinessEvent` lifecycle events (execution, amendment, termination) and no loader into a real database.
- The Python runtime stamps `@version` as `0.0.0` and writes decimals as strings. The manifest records the real CDM version.
- Repo party roles follow the CDM sample's convention (Party1 = seller, interest payer); I have not had them reviewed by a repo specialist.
