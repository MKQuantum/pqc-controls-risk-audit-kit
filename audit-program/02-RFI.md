# Request for Information (RFI)  
**PQC Readiness Review – Toy Bank (Synthetic)**

**Purpose:** List the artefacts Internal / External Audit will request so that auditees can prepare them in advance and auditors can work efficiently.  
**Aligned to:** IIA Performance Standard 2201 (Planning Considerations) and the CFDIR / MKQuantum kit.

---

## Instructions for the auditee

1. Supply each item in electronic form (PDF, JSON, Markdown or CSV as appropriate).
2. Indicate “Not available” or “Not applicable” with a short explanation where an item does not exist.
3. All data in this toy environment is synthetic; real institutions would substitute production or production-like artefacts.

---

## A. Governance and strategy

| # | Artefact | Source in toy bank | Notes |
|---|----------|--------------------|-------|
| A1 | Quantum / Cryptography policy (current version) | Referenced in PQC-GOV-01 & PQC-MIG-01 | `policies/cryptography-policy-v0.3 (draft)` |
| A2 | Board / Technology Risk Committee paper or minutes showing quantum risk ownership | PQC-GOV-01 evidence list | Simulated |
| A3 | Named executive owner and RACI for quantum readiness | PQC-GOV-01 config | CISO (toy) |
| A4 | Multi-year PQC migration roadmap / programme plan | PQC-MIG-01 | Milestones to 2029 |
| A5 | Exception / risk-acceptance log for classical crypto | Referenced under agility & migration | |

## B. Cryptographic inventory and discovery

| # | Artefact | Source in toy bank | Notes |
|---|----------|--------------------|-------|
| B1 | CALM architecture file | `architectures/toy-bank.architecture.json` | Declared assets & transport |
| B2 | Latest CBOM (CycloneDX) | `crypto-diff` output / samples | Simulated |
| B3 | Declared-vs-observed delta report | `crypto-diff/samples/report.md` or generated | Primary inventory evidence |
| B4 | Findings JSON | `crypto-diff/samples/findings.json` | Machine-readable |
| B5 | Coverage metrics vs target (80 %) | Inside the report | |

## C. Data exposure (HNDL)

| # | Artefact | Source in toy bank | Notes |
|---|----------|--------------------|-------|
| C1 | Data classification / retention schedule for ledger, trade store, archive | PQC-HNDL-01 on the three data nodes | 7 / 15 / 25 year lifetimes |
| C2 | Sample of long-lived trades (CDM) | `cdm-component/samples/` | Repo & FX forward |
| C3 | Manifest with years-to-maturity | `cdm-component/samples/manifest.json` | |
| C4 | Encryption-at-rest configuration for the three stores | Referenced in HNDL controls | AES-256 / TDE |

## D. Third-party / supply-chain

| # | Artefact | Source in toy bank | Notes |
|---|----------|--------------------|-------|
| D1 | Inventory of external crypto-dependent links | CALM relationships to payment-network & kyc-vendor | |
| D2 | Vendor attestation or questionnaire responses | None (deliberate gap) | Expected finding |
| D3 | Contractual language requiring PQC roadmap disclosure | Not present | |

## E. Cryptographic agility

| # | Artefact | Source in toy bank | Notes |
|---|----------|--------------------|-------|
| E1 | TLS profile / algorithm configuration for API gateway | PQC-AGI-01 on api-gateway | Hybrid pilot declared |
| E2 | Token-signing algorithm configuration | identity-service | Hard-coded ES256 noted |
| E3 | Message-signing library inventory (payments) | payments-gateway | Not yet PQC-capable |

## F. Key management and PKI

| # | Artefact | Source in toy bank | Notes |
|---|----------|--------------------|-------|
| F1 | Key inventory export / HSM attestation | KMS node + CCC.KeyMgmt controls | |
| F2 | Approved algorithm list | CCC.KeyMgmt.CN06 parameters | Includes hybrid; PQC signatures pending |
| F3 | Root / issuing CA certificates and CP/CPS | internal-ca | RSA-3072 root (declared) |
| F4 | Key rotation records | CCC.KeyMgmt.CN03 | 365-day target |

## G. Incident response and evidence

| # | Artefact | Source in toy bank | Notes |
|---|----------|--------------------|-------|
| G1 | Crypto-compromise playbook | PQC-IR-01 | Exists; never exercised |
| G2 | Evidence of last algorithm-swap test | “never” | Deliberate gap |
| G3 | Audit-evidence vault contents list | Node + SDLC evidence controls | |

## H. SDLC / change

| # | Artefact | Source in toy bank | Notes |
|---|----------|--------------------|-------|
| H1 | CI/CD pipeline configuration showing crypto-scan gate | ci-cd-pipeline | |
| H2 | Branch-protection / peer-review evidence | SDLC controls | |
| H3 | Release approval records | SDLC.REL style | |

---

## Response format

Please return a completed copy of this table with a column “Location / Link / Comment” filled in, plus the electronic files themselves, by the date agreed in the Audit Plan.
