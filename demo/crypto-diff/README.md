# crypto-diff: declared vs observed cryptography

Compares what the toy bank **declares** about its cryptography (the CALM model) with what scanners **observe**
(a CycloneDX CBOM), and reports the differences. It produces the "declared-vs-observed delta report" listed as
evidence for control PQC-INV-01.

The observed side is **simulated** until the bank is deployed. Simulated output is marked as such in the CBOM
and in the report, and is not evidence about a real system.

## Run

```bash
python3 -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt            # only needed for --validate; the diff itself uses the standard library
A=../architectures/toy-bank.architecture.json

python -m cbom_diff simulate --architecture $A --out out/observed.cbom.json --validate
python -m cbom_diff diff --architecture $A --cbom out/observed.cbom.json --out-dir out --validate
python tests/run_tests.py                  # 14 tests
```

`simulate --scenario faithful` writes a CBOM identical to the declaration; the diff must report nothing for it
(a regression baseline). `samples/` holds the default scenario's CBOM, `report.md` and `findings.json`.

Exit codes: 0 pass, 1 blocking findings or coverage below target (`--fail-on high|medium|low|info|never`), 2 bad input.

## What it compares

**Declared** (read from the CALM model):

- each node's `declared-crypto-assets` (certificates, keys, key exchange)
- each connection's `pqc-transport` control: protocol version, key exchange, authentication, pqc-status
- the coverage target in the `pqc-crypto-inventory` control, and each node's HNDL rating

**Observed** (read from CBOM `cryptographic-asset` components, CycloneDX 1.6): algorithms, certificates, keys and
protocols. Scanners link findings to the model with component properties:

| Property | Meaning |
|---|---|
| `calm:node-id` | node the asset was found on |
| `calm:asset` | declared asset name it corresponds to |
| `calm:relationship-id` | connection a protocol observation belongs to |
| `calm:observed-by` | method (tls-probe, config-scan, code-scan, key-store-export) |

Untagged certificates, keys and protocols are reported as orphans. Plain algorithm entries are catalogue data.

## Findings

| Status | Meaning | Severity |
|---|---|---|
| mismatch / weak | observed protection is lower than declared, or weak crypto (RSA under 2048, SHA-1, TLS under 1.2) | high |
| undeclared | in the CBOM, not in the model (embedded private keys and weak assets are high) | medium, high |
| orphan | no CALM mapping | medium |
| not-observed | declared, no scan evidence | low, medium for key custody or high-HNDL links |
| coverage | observed share of declared items below the target | medium |
| drift-different | same protection class, different algorithm | low |
| drift-stronger | observed is stronger than declared (update the model) | info |

The report also has a separate **quantum exposure** section: key-exchange classes, whether the model's hybrid/PQC
claims are verified, and the harvest-now-decrypt-later priority list (high-HNDL links still on classical key exchange).
That section is migration priority, not drift, and does not affect the verdict.

## Default scenario (see `cbom_diff/simulate.py`)

20 findings: 4 high, 4 medium, 9 low, 3 info; coverage 75% against an 80% target, so the verdict is FAIL.
High: weaker root CA (RSA-2048, declared RSA-3072), a TLS downgrade on `conn-gateway-identity`, a hard-coded
private key in `core-ledger`, and an RSA-1024 SHA-1 certificate on `regulatory-reporting`.
Exposure: three high-HNDL links (`conn-trade-cdmstore`, `conn-reporting-cdmstore`, `conn-ledger-archive`) are still classical.

## Limits

- Severity rules are my defaults. The audit kit's matrix is still marked "Planned", so nothing here follows it.
- Real scanners will not emit `calm:*` properties by themselves. Mapping hosts, ports and repositories to CALM
  ids is the integration work that remains.
- Algorithm matching covers RSA, ECDSA/ECDH, X25519, DH, EdDSA, ML-KEM, ML-DSA, SLH-DSA, AES and common weak
  primitives. Unrecognised names show up as low-severity "unparseable" findings.
- Tested against CycloneDX 1.6 only. One protocol observation is matched per connection; extras are reported as undeclared.
- Not checked: certificate expiry against policy, key rotation, and cipher suites beyond key exchange and authentication.
- A clean result means the model and the scan agree. It does not show the scan found everything.
