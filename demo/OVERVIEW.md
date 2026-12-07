# Toy Bank – PQC Audit Foundation

**Synthetic regulated bank** described in FINOS CALM, ready for a Post-Quantum Cryptography (PQC) readiness audit aligned with the [CFDIR / MKQuantum PQC Controls, Risk & Audit Resource Kit](https://github.com/MKQuantum/pqc-controls-risk-audit-kit).

All data is synthetic. Nothing in this package is a real bank, a real compliance claim, or production evidence.

---

## Purpose

This package lets internal or external auditors practise (or demonstrate) a complete PQC readiness review against a realistic financial-services architecture. It supplies:

1. A machine-readable architecture (CALM) that **declares** cryptographic intent.
2. Control requirements mapped to the kit’s risk domains.
3. Synthetic CDM trades (FINOS Common Domain Model) that exercise long-lived data exposure (HNDL).
4. A declared-vs-observed crypto-diff tool that produces audit findings.
5. A full set of audit-program documents (Plan, RFI, Program, Report) aligned with Institute of Internal Auditors (IIA) practice.

---

## Why this matters now – December 2026 NSA and industry guidance

On **2 December 2026** the U.S. National Security Agency issued an advisory urging National Security Systems (NSS) owners, operators and vendors to **immediately accelerate** the transition to post-quantum cryptography. The advisory cites responsible disclosures by frontier AI companies of discoveries that affect the security of some cryptographic systems *currently in use*, alongside the long-standing quantum computing threat. Adversaries are already collecting encrypted traffic for later decryption (“harvest now, decrypt later”).

Key points from the NSA release and accompanying Cybersecurity Advisory (“Immediate Actions to Push Toward Post-Quantum”):

- Prioritise implementation of **CNSA 2.0**.
- **Inventory** cryptographic dependencies (public-key algorithms, digital signatures, firmware validation, TLS, IPsec, SSH, PKI, code signing, etc.).
- Prioritise quantum-resistant **firmware signatures and hardware roots of trust** (hard or impossible to update after acquisition).
- Specify CNSA 2.0 requirements in acquisitions and prefer validated products.
- Develop transition plans for fielded equipment, including hardware replacement where necessary.
- Ensure systems support **cryptographic agility** (processing power, memory, capacity for future algorithm updates).
- Track and report quantum-vulnerable systems.

The same day, a joint statement from OpenAI, Anthropic, Cloudflare, Google and other major technology companies urged organisations to adopt post-quantum cryptography **“as soon as possible”** and to accelerate migration. Industry leaders characterised the developments as urgent while stressing responsible disclosure and the continued need for a planned, prioritised transition.

A parallel joint U.S. government statement (NSA, CISA and the Office of the National Cyber Director) assessed that the recent advances **do not present an immediate and widespread threat** to current cryptography, underscoring the importance of measured but accelerated action rather than panic.

**How the toy bank supports this guidance**

| NSA / industry priority | How the toy bank helps an auditor practise it |
|-------------------------|-----------------------------------------------|
| Inventory cryptographic dependencies | CALM model declares every crypto asset and every connection’s transport policy; crypto-diff compares declared vs observed |
| Assess risk (especially long-lived data) | HNDL ratings and CDM trades with years-to-maturity make harvest-now-decrypt-later exposure concrete |
| Triage and implement (agility, migration, PKI) | PQC-AGI, PQC-MIG, PQC-KMS and CCC key-management controls are already attached to the relevant nodes |
| Firmware / root-of-trust and third-party risk | Deliberate gaps (classical high-HNDL links, vendor-controlled paths, unexercised incident playbook) give the audit findings to report |
| Evidence and independent review | Full IIA-aligned Audit Plan, RFI, Program and Report template map directly onto the CFDIR / MKQuantum risk domains |

This package therefore lets auditors rehearse the exact activities the December 2026 guidance elevates from “important” to “immediate”.

Sources:  
- [NSA Press Release – Immediate Transition to Post-Quantum Cryptography (2 Dec 2026)](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/)  
- [CBC News coverage of the joint tech-company warning](https://www.cbc.ca/news/world/us-ai-tech-cryptography-joint-warning-9.7446062)  
- NSA Cybersecurity Advisory “Immediate Actions to Push Toward Post-Quantum” (linked from the press release)

---

## FINOS Projects Used

| Project | Role in the toy bank |
|---------|----------------------|
| **[CALM](https://calm.finos.org)** (Common Architecture Language Model) | Architecture-as-code: 28 nodes, 36 relationships, 3 business flows, declared crypto assets and transport controls. Schema release 1.3. |
| **[Common Cloud Controls (CCC)](https://ccc.finos.org)** | Key-management controls applied to the KMS node (rotation, approved algorithms, HSM custody). Catalog version references are illustrative. |
| **[SDLC Common Controls](https://sdlc-common-controls.finos.org)** | Delivery and evidence controls applied to the CI/CD pipeline and audit-evidence vault. |
| **[Common Domain Model (CDM)](https://www.finos.org/common-domain-model)** | Synthetic repo and FX-forward trades (CDM 7.12.0) that populate the trade store and demonstrate long confidentiality lifetimes. |

---

## Architecture at a Glance

```
                    ┌─────────────────────────────────────────────────────────┐
                    │                 Cloud Sandbox Account                    │
┌──────────┐        │  ┌─────────────┐   ┌──────────────┐   ┌──────────────┐  │
│ Retail   │───────▶│  │ API Gateway │──▶│ Identity     │   │ Payments     │  │
│ Customer │        │  │ (edge TLS)  │   │ Service      │   │ Gateway      │  │
└──────────┘        │  └──────┬──────┘   └──────┬───────┘   └──────┬───────┘  │
                    │         │                 │                  │          │
┌──────────┐        │         ▼                 ▼                  ▼          │
│ Treasury │───────▶│  ┌─────────────┐   ┌──────────────┐   ┌──────────────┐  │
│ Trader   │        │  │ Core Ledger │──▶│ Ledger DB    │   │ CDM Trade    │  │
└──────────┘        │  │             │   │              │   │ Store        │  │
                    │  └──────┬──────┘   └──────────────┘   └──────┬───────┘  │
                    │         │                                    │          │
                    │         ▼                                    ▼          │
                    │  ┌─────────────┐                      ┌──────────────┐  │
                    │  │ Regulatory  │─────────────────────▶│ Records      │  │
                    │  │ Reporting   │                      │ Archive      │  │
                    │  └─────────────┘                      └──────────────┘  │
                    │                                                         │
                    │  Security plane: KMS (HSM) · Internal CA · SIEM ·       │
                    │  CI/CD · Crypto Scanner · CBOM Repo · Evidence Vault    │
                    └─────────────────────────────────────────────────────────┘
```

**Zones:** edge, core, data, security.  
**External parties:** payment network, KYC vendor (vendor-controlled crypto).  
**Deliberate gaps** (so the audit has findings): classical TLS on high-HNDL links, RSA-2048 root CA, hard-coded keys, missing hybrid KEMs, unexercised incident playbook, etc.

---

## How the pieces fit the PQC kit risk domains

| Kit risk domain | Control ID(s) in model | Applied at |
|-----------------|------------------------|------------|
| Governance and accountability | PQC-GOV-01 | architecture |
| Cryptographic inventory | PQC-INV-01 | architecture |
| Data exposure (HNDL) | PQC-HNDL-01 | ledger-db, cdm-trade-store, records-archive |
| Third-party dependencies | PQC-3P-01 | payment-network, kyc-vendor |
| Cryptographic agility | PQC-AGI-01 | api-gateway, identity-service, payments-gateway |
| Migration programme | PQC-MIG-01 | architecture |
| Key management and PKI | PQC-KMS-01 | kms, internal-ca |
| Incident response | PQC-IR-01 | architecture |
| Transport policy | PQC-TLS-01 | all `connects` relationships |

CCC key-management controls and SDLC delivery/evidence controls are also attached to the relevant nodes.

---

## Package layout

```
toy-bank-pqc-audit/
├── OVERVIEW.md                          # This file
├── README.md                            # Original CALM-focused readme
├── architectures/
│   └── toy-bank.architecture.json       # Full CALM model
├── patterns/
│   └── pqc-ready-bank.pattern.json      # Pattern that requires the PQC controls
├── controls/                            # Requirement schemas (PQC, CCC, SDLC)
├── cdm-component/                       # Synthetic CDM trade generator + samples
├── crypto-diff/                         # Declared-vs-observed comparison tool
├── audit-program/                       # IIA-aligned audit documents
│   ├── 01-Audit-Plan.md
│   ├── 02-RFI.md
│   ├── 03-Audit-Program.md
│   └── 04-Audit-Report-Template.md
├── docs/
├── samples/
└── url-mapping.json                     # Maps placeholder control URLs to local files
```

---

## Quick start – set up for an audit

### 1. Prerequisites
- Python 3.11+
- Node.js 18+ (for CALM CLI)
- Optional: Docker

### 2. Validate the architecture
```bash
npm install -g @finos/calm-cli
calm validate -a architectures/toy-bank.architecture.json -u url-mapping.json
calm validate -p patterns/pqc-ready-bank.pattern.json -a architectures/toy-bank.architecture.json -u url-mapping.json
```

### 3. Generate / inspect synthetic CDM trades
```bash
cd cdm-component
python3 -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
python -m cdm_synth.generate --count 50 --seed 42 --out out
# samples/ already contains a deterministic set (seed 42)
```

### 4. Run the declared-vs-observed crypto diff
```bash
cd crypto-diff
python3 -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
A=../architectures/toy-bank.architecture.json
python -m cbom_diff simulate --architecture $A --out out/observed.cbom.json --validate
python -m cbom_diff diff --architecture $A --cbom out/observed.cbom.json --out-dir out --validate
# See samples/ for a pre-run report that already shows high findings
```

### 5. Use the audit program
Open `audit-program/` and follow the four documents in order. The RFI lists the exact artifacts the model and tools produce; the Program maps procedures to the kit’s risk domains and the IIA Attribute / Performance Standards.

---

## Important disclaimers

- **Synthetic only.** Parties, LEIs, ISINs, trades, keys and findings are fictional.
- **Simulated observation.** The CBOM produced by `crypto-diff` is simulated until real scanners are wired.
- **Illustrative controls.** CCC and SDLC mappings are a subset chosen for demonstration; they are not a complete certification claim.
- **No production use.** Do not treat any output as evidence of a real institution’s posture.

---

## References

- PQC Controls, Risk & Audit Kit: https://github.com/MKQuantum/pqc-controls-risk-audit-kit
- Risk and Controls Matrix: https://github.com/MKQuantum/pqc-controls-risk-audit-kit/blob/main/risk-controls-matrix/PQC_Risk_and_Controls_Matrix.md
- FINOS CALM: https://calm.finos.org
- FINOS CCC: https://ccc.finos.org
- FINOS CDM: https://cdm.finos.org
- Institute of Internal Auditors: https://www.theiia.org
