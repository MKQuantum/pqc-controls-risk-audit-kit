# Audit Program – PQC Readiness Review  
**Toy Bank (Synthetic)**

**Purpose:** Structured list of procedures auditors execute.  
**Aligned to:** IIA Performance Standards 2200–2300 (Engagement Planning & Performing) and the CFDIR / MKQuantum risk domains.

Each procedure references the control ID(s) and the primary evidence source in the toy bank.

---

## Legend

| Code | Meaning |
|------|---------|
| D | Design test (is the control suitably designed?) |
| OE | Operating-effectiveness test (did it operate as designed in the period?) |
| H / M / L | Expected severity if the control fails (High / Medium / Low) |

---

## 1. Governance and accountability (PQC-GOV-01)

| Proc # | Procedure | Type | Evidence | Expected finding if fail |
|--------|-----------|------|----------|--------------------------|
| 1.1 | Confirm a named executive owner exists and is documented | D | CALM PQC-GOV-01 config | H |
| 1.2 | Inspect most recent board / committee paper for quantum risk | OE | Simulated minutes / policy | H |
| 1.3 | Verify policy explicitly addresses PQC and crypto-agility | D | Cryptography policy reference | H |

## 2. Cryptographic inventory (PQC-INV-01)

| Proc # | Procedure | Type | Evidence | Expected finding if fail |
|--------|-----------|------|----------|--------------------------|
| 2.1 | Obtain the CALM model and extract all `declared-crypto-assets` and PQC-TLS-01 entries | D | architecture JSON | — |
| 2.2 | Obtain the CBOM and the declared-vs-observed report | OE | crypto-diff output | — |
| 2.3 | Recalculate coverage % and compare to the 80 % target | OE | report summary | M (coverage) |
| 2.4 | For each High finding in the report, trace to a declared asset or relationship | OE | findings.json | H |
| 2.5 | Confirm scanner properties (`calm:node-id`, `calm:asset`, …) are present on observed items | D | CBOM | M |

## 3. Data exposure / HNDL (PQC-HNDL-01)

| Proc # | Procedure | Type | Evidence | Expected finding if fail |
|--------|-----------|------|----------|--------------------------|
| 3.1 | Identify nodes with HNDL rating “high” | D | ledger-db, cdm-trade-store, records-archive | — |
| 3.2 | Confirm confidentiality lifetime and retention values are documented | D | control config | M |
| 3.3 | Sample CDM trades; verify years-to-maturity aligns with the HNDL rating | OE | manifest.json + sample trades | H for long-dated classical links |
| 3.4 | Confirm encryption-at-rest is declared (AES-256 family) | D | control evidence list | M |
| 3.5 | Test that high-HNDL connections still on classical KEX are flagged | OE | crypto-diff quantum-exposure section | H |

## 4. Third-party dependencies (PQC-3P-01)

| Proc # | Procedure | Type | Evidence | Expected finding if fail |
|--------|-----------|------|----------|--------------------------|
| 4.1 | List all relationships marked vendor-controlled | D | CALM relationships | — |
| 4.2 | Request vendor attestation / questionnaire | OE | RFI response (expected “none”) | M |
| 4.3 | Confirm the model records the absence of attestation as a known gap | D | architecture notes | L |

## 5. Cryptographic agility (PQC-AGI-01)

| Proc # | Procedure | Type | Evidence | Expected finding if fail |
|--------|-----------|------|----------|--------------------------|
| 5.1 | For api-gateway, identity-service, payments-gateway: confirm algorithms-configurable flag and abstraction layer | D | control config | M |
| 5.2 | Test whether hybrid mode is supported where claimed | OE | gateway TLS profile / pilot evidence | M |
| 5.3 | Confirm rollback plan exists for the edge hybrid pilot | D | evidence list | L |

## 6. Migration programme (PQC-MIG-01)

| Proc # | Procedure | Type | Evidence | Expected finding if fail |
|--------|-----------|------|----------|--------------------------|
| 6.1 | Obtain programme plan and milestone dates | D | control config | H |
| 6.2 | Assess whether milestones are still realistic given current inventory coverage | OE | plan + crypto-diff | M |
| 6.3 | Confirm dependency (vendor roadmap) register exists or is noted as missing | D | control config | M |

## 7. Key management and PKI (PQC-KMS-01 + CCC)

| Proc # | Procedure | Type | Evidence | Expected finding if fail |
|--------|-----------|------|----------|--------------------------|
| 7.1 | Confirm HSM custody is required and attested | D/OE | CCC.KeyMgmt.CN07 + evidence | H |
| 7.2 | Verify approved-algorithm list and that hybrid is included | D | CCC.KeyMgmt.CN06 parameters | M |
| 7.3 | Test automatic rotation setting ≤ 365 days | OE | CCC.KeyMgmt.CN03 | M |
| 7.4 | Compare declared root-CA algorithm with observed (crypto-diff) | OE | findings F-001 style | H if weaker |
| 7.5 | Confirm PQC signature roadmap status is documented | D | control config | L |

## 8. Transport / TLS policy (PQC-TLS-01)

| Proc # | Procedure | Type | Evidence | Expected finding if fail |
|--------|-----------|------|----------|--------------------------|
| 8.1 | Extract all relationship-level PQC-TLS-01 entries | D | architecture | — |
| 8.2 | For a sample of connections, compare declared protocol / KEX / pqc-status with observed | OE | crypto-diff | H for downgrade |
| 8.3 | Confirm target-state (hybrid / PQC) is recorded for classical links | D | control config | L |

## 9. Incident response (PQC-IR-01)

| Proc # | Procedure | Type | Evidence | Expected finding if fail |
|--------|-----------|------|----------|--------------------------|
| 9.1 | Obtain the crypto-compromise playbook | D | control evidence | M |
| 9.2 | Confirm whether an emergency algorithm-swap exercise has been performed | OE | “never” | M |
| 9.3 | Assess whether lessons-learned from any exercise feed back into the migration plan | OE | (none) | L |

## 10. SDLC and evidence controls

| Proc # | Procedure | Type | Evidence | Expected finding if fail |
|--------|-----------|------|----------|--------------------------|
| 10.1 | Confirm CI/CD runs a crypto scan and publishes to the CBOM repository | D/OE | ci-cd-pipeline + crypto-diff flow | M |
| 10.2 | Verify evidence vault receives CBOM, logs and SDLC attestations | D | relationships + SDLC controls | M |
| 10.3 | Sample one release and confirm approval gate and peer review | OE | SDLC evidence | L |

---

## Working-paper expectations

For each procedure record:
- Procedure number and description
- Evidence examined (file name / path / extract)
- Result (Satisfactory / Exception)
- Finding reference (if any)
- Auditor initials and date

---

## Cross-reference to the kit matrix

The procedures above map directly onto the risk categories in  
https://github.com/MKQuantum/pqc-controls-risk-audit-kit/blob/main/risk-controls-matrix/PQC_Risk_and_Controls_Matrix.md  
(Strategy and Governance, People and Knowledge, Cryptographic Inventory, Data Exposure, Third-Party, Agility, Migration, Key Management, Incident Response).
