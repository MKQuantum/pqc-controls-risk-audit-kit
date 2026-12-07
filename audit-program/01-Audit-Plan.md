# Audit Plan – Post-Quantum Cryptography Readiness Review  
**Toy Bank (Synthetic)**

**Document status:** Draft for educational / demonstration use  
**Aligned to:** Institute of Internal Auditors (IIA) International Standards for the Professional Practice of Internal Auditing (Attribute Standards 1000–1300, Performance Standards 2000–2600)  
**Reference kit:** [MKQuantum / CFDIR PQC Controls, Risk & Audit Resource Kit](https://github.com/MKQuantum/pqc-controls-risk-audit-kit)

---

## 1. Engagement overview

| Item | Detail |
|------|--------|
| **Engagement title** | Post-Quantum Cryptography (PQC) Readiness Review – Toy Bank |
| **Engagement type** | Assurance (internal or external) |
| **Primary objective** | Form an independent opinion on the design and operating effectiveness of controls that address quantum-related cryptographic risk |
| **Scope period** | Architecture and evidence as of the date of the CALM model and the simulated CBOM (2026-12-05) |
| **Auditee** | Toy Bank Platform (synthetic) – Security Engineering, Architecture, Risk, and CI/CD owners |
| **Auditor** | Internal Audit / External Assurance (to be assigned) |
| **Reporting to** | Technology Risk Committee / Audit Committee (simulated) |

## 2. Objectives (IIA Standard 2100 / 2200)

1. Assess whether governance and accountability for quantum risk are defined and operating.
2. Evaluate the completeness and accuracy of the cryptographic inventory (declared vs observed).
3. Test controls over long-lived sensitive data exposure (harvest-now-decrypt-later / HNDL).
4. Review third-party cryptographic dependencies and attestation status.
5. Assess cryptographic agility and migration programme design.
6. Examine key management / PKI and incident-response readiness for cryptographic compromise.
7. Identify deficiencies and rate residual risk against the organisation’s risk appetite (simulated).

## 3. Scope

**In scope**
- CALM architecture (`architectures/toy-bank.architecture.json`) and all attached PQC, CCC and SDLC controls.
- Synthetic CDM trade store and records archive (HNDL-rated data).
- Declared-vs-observed crypto-diff results and simulated CBOM.
- KMS, Internal CA, CI/CD pipeline, evidence vault.
- Third-party links (payment network, KYC vendor).

**Out of scope**
- Real cloud infrastructure or production systems.
- Physical security, non-cryptographic application controls, financial-statement assertions.
- Full CCC / SDLC catalog certification (only the mapped subset is tested).

## 4. Risk domains covered (from the kit matrix)

| Risk domain | Primary control IDs |
|-------------|---------------------|
| Strategy and Governance | PQC-GOV-01, PQC-MIG-01 |
| Cryptographic inventory | PQC-INV-01 |
| Data exposure (HNDL) | PQC-HNDL-01 |
| Third-party dependencies | PQC-3P-01 |
| Cryptographic agility | PQC-AGI-01 |
| Key management and PKI | PQC-KMS-01 (+ CCC.KeyMgmt.*) |
| Incident response | PQC-IR-01 |
| Transport / TLS policy | PQC-TLS-01 |
| SDLC / evidence | SDLC delivery & evidence controls |

## 5. Approach and methodology

1. **Planning** – Confirm scope, issue RFI, obtain architecture and evidence package.
2. **Understanding** – Walk through CALM model, control mappings and deliberate gaps.
3. **Testing** – Design and operating-effectiveness tests listed in the Audit Program.
4. **Evaluation** – Rate findings (High / Medium / Low / Info) consistent with the crypto-diff severity model and the kit matrix.
5. **Reporting** – Issue the Audit Report with deficiencies, residual risk and recommendations.

Evidence sources include the CALM model itself, control requirement JSON, CDM sample trades, crypto-diff report, and simulated policy / runbook artefacts referenced in the model.

## 6. Timeline (illustrative)

| Phase | Duration | Deliverable |
|-------|----------|-------------|
| Planning & RFI | 3–5 days | Signed Audit Plan, completed RFI responses |
| Fieldwork | 5–8 days | Working papers, findings log |
| Reporting | 3–5 days | Draft then final Audit Report |

## 7. Roles and responsibilities

| Role | Responsibility |
|------|----------------|
| Engagement Lead | Overall quality, opinion, communication with Audit Committee |
| Auditor(s) | Execute procedures, document evidence, draft findings |
| Auditee (Security / Architecture) | Provide RFI artefacts, walkthroughs, management responses |
| Technology Risk Committee | Receive final report, track remediation |

## 8. Independence and objectivity (IIA 1100)

Auditors confirm organisational independence from the design and operation of the Toy Bank platform and from the teams that produced the CALM model and synthetic data.

## 9. Quality assurance

Work papers and the final report are subject to internal quality review before issuance (IIA 1300 / 1310).

---

**Approval**

| Role | Name | Date | Signature |
|------|------|------|-----------|
| Engagement Lead | | | |
| Auditee representative | | | |
| CAE / Partner | | | |
