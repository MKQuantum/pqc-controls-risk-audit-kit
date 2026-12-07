# Audit Report – Post-Quantum Cryptography Readiness  
**Toy Bank (Synthetic)**

**Report date:** [YYYY-MM-DD]  
**Engagement period:** Architecture and evidence as of 2026-12-05  
**Distribution:** Technology Risk Committee, Audit Committee, CISO (toy)  
**Classification:** Internal / Demonstration only

---

## 1. Executive summary

### Opinion
[Satisfactory / Needs Improvement / Unsatisfactory]

On the basis of the work performed, the design and operating effectiveness of controls addressing quantum-related cryptographic risk at the Toy Bank platform are rated **[rating]**.

### Key messages
- Inventory coverage stands at **75 %** against an 80 % target (simulated CBOM).
- **4 High** findings were identified (weaker root CA, TLS downgrade, embedded private key, weak undeclared certificate).
- Three high-HNDL data flows remain on classical key exchange (harvest-now-decrypt-later priority).
- Migration programme exists but is still in the discovery phase; emergency algorithm-swap has never been exercised.
- Third-party (payment network, KYC vendor) cryptographic attestations are absent.

### Residual risk
Overall residual quantum risk is assessed as **High** until the High findings are remediated and hybrid/PQC coverage of long-lived data paths is improved.

---

## 2. Background and scope

The review examined the synthetic Toy Bank architecture expressed in FINOS CALM, the attached PQC / CCC / SDLC controls, synthetic CDM trades, and the declared-vs-observed crypto-diff results. The engagement followed the Audit Plan and the procedures in the Audit Program. All data is fictional; findings illustrate method, not a real institution’s posture.

---

## 3. Summary of findings

| ID | Title | Severity | Control(s) | Status |
|----|-------|----------|------------|--------|
| F-001 | Root CA algorithm weaker than declared (RSA-2048 vs RSA-3072) | High | PQC-KMS-01 | Open |
| F-002 | TLS version downgrade on gateway–identity link | High | PQC-TLS-01 | Open |
| F-003 | Hard-coded private key in core-ledger | High | PQC-KMS-01 / INV-01 | Open |
| F-004 | Weak undeclared certificate (RSA-1024 / SHA-1) | High | PQC-INV-01 | Open |
| F-005–F-008 | Coverage gaps, undeclared endpoints, missing observations | Medium | INV / TLS / 3P | Open |
| F-009–F-017 | Not-observed assets, third-party non-observability | Low | Various | Open |
| F-018–F-020 | Observed stronger than declared (info) | Info | — | Noted |

(Full detail is in the crypto-diff report and working papers.)

---

## 4. Detailed findings and recommendations

### F-001 – Root CA weaker than declared
**Condition:** Observed root CA is RSA-2048; model declares RSA-3072.  
**Criteria:** PQC-KMS-01 / approved algorithm and key-length policy.  
**Cause:** Inventory or issuance process drift.  
**Impact:** Reduced classical security margin; signals weak change control over PKI.  
**Recommendation:** Re-issue root (or correct the model), enforce algorithm policy in the CA, and re-run the inventory comparison.  
**Management response:** [to be completed]  
**Target date:** [ ]

### F-002 – TLS downgrade
**Condition:** conn-gateway-identity observed as TLS 1.2; declared TLS 1.3.  
**Recommendation:** Enforce minimum TLS 1.3 on the identity path; update monitoring.  

### F-003 – Embedded private key
**Condition:** Hard-coded RSA-2048 key found in core-ledger source.  
**Recommendation:** Remove, rotate, move to KMS; add secret-scanning gate to CI/CD.  

### F-004 – Weak undeclared certificate
**Condition:** RSA-1024 / SHA-1 certificate on regulatory-reporting.  
**Recommendation:** Revoke, replace with approved algorithm, add to declared assets or remove.  

*(Continue for Medium / Low findings as required by local reporting standards.)*

---

## 5. Quantum exposure (migration priority)

- Key-exchange posture across observed connections: majority classical.
- High-HNDL links still on classical KEX (priority for hybrid migration):
  - conn-trade-cdmstore
  - conn-reporting-cdmstore
  - conn-ledger-archive
- Hybrid/PQC claims in the model: 1 verified, none contradicted in the simulated run.

---

## 6. Positive observations

- CALM model exists and is version-controlled; controls are machine-readable.
- Edge TLS hybrid pilot is declared and (in the simulation) partially observed.
- CCC key-management controls (rotation, approved list, HSM) are explicitly attached to the KMS.
- Synthetic CDM trades provide a concrete HNDL test set with years-to-maturity.

---

## 7. Conclusion and next steps

The Toy Bank demonstrates a workable pattern for expressing cryptographic intent in architecture-as-code and comparing it with observed inventory. The High findings and coverage shortfall mean the current simulated posture would not be considered ready for a production quantum-risk opinion.

**Recommended management actions (priority order)**  
1. Remediate the four High findings.  
2. Raise inventory coverage above the 80 % target.  
3. Move the three high-HNDL classical links to hybrid KEM.  
4. Obtain or document third-party cryptographic attestations.  
5. Exercise the emergency algorithm-swap playbook.  
6. Advance the migration programme from discovery into hybrid deployment.

---

## 8. Distribution and follow-up

This report will be presented to the Technology Risk Committee. Remediation will be tracked through the normal issue-management process; a follow-up review is recommended within six months of the final report date.

---

**Prepared by:** [Engagement Lead]  
**Reviewed by:** [Quality reviewer]  
**Date:** [ ]
