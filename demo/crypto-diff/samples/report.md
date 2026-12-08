# PQC inventory audit: declared vs observed

**Model:** Toy bank - PQC audit foundation v0.1.0  
**Observed:** SIMULATED CBOM, CycloneDX 1.6, taken 2026-12-05T00:00:00Z, scenario `default-v1`  
**Control:** PQC-INV-01 (cryptographic inventory), with PQC-TLS-01, PQC-KMS-01, PQC-3P-01 and PQC-HNDL-01 references

> The observed side is simulated, not scanned. Findings show that the method works; they are not evidence about a real system.

## Verdict: FAIL

- 4 finding(s) at or above 'high'
- inventory coverage below target

- Inventory coverage: **75%** (27 of 36 declared items observed), target 80%
- Matched exactly: 21 comparison(s)
- Findings: 4 high, 4 medium, 9 low, 3 info

## Findings (20)

### High (4)

**F-001** · `internal-ca/root-ca` · PQC-KMS-01  
Algorithm differs from declaration (weaker).  
Declared: RSA-3072 → Observed: RSA-2048 (certificate, subject CN=internal-ca.toybank.example, expires 2036-01-15T00:00:00Z)  
RSA-2048 is smaller than declared RSA-3072

**F-002** · `conn-gateway-identity` · PQC-TLS-01  
Protocol version lower than declared.  
Declared: TLS1.3 → Observed: TLS 1.2  
Downgrade relative to the declared design.

**F-003** · `core-ledger` · PQC-KMS-01  
Embedded key material in code.  
Declared: not in model → Observed: hard-coded export signing key: RSA-2048 (key, private-key, 2048 bits) at src/ledger/legacy/export.py:42  
Add it to the model's declared-crypto-assets, or remove it.

**F-004** · `regulatory-reporting` · PQC-INV-01  
Weak undeclared cryptographic asset.  
Declared: not in model → Observed: legacy-reporting-cert: RSA-1024 (certificate, subject CN=legacy-reporting.toybank.example, expires 2027-01-15T00:00:00Z)  
RSA modulus below 2048 bits; deprecated primitive (SHA-1/MD5/DES/RC4)

### Medium (4)

**F-005** · `internal-ca/issuing-ca` · PQC-KMS-01  
Declared crypto asset not observed.  
Declared: ECDSA-P256 → Observed: no scan evidence  
Coverage gap: extend discovery (key-store export, code or config scan) to this asset.

**F-006** · `inventory` · PQC-INV-01  
Inventory coverage below target.  
Declared: 80% target (PQC-INV-01) → Observed: 75% (27/36)  
Declared items with no matching scan evidence; see the not-observed findings.

**F-007** · `api-gateway` · PQC-TLS-01  
Undeclared protocol endpoint.  
Declared: not in model → Observed: TLS 1.2 / ECDH-P256 / RSA-2048  
Listener or link not described by the model; it may be a legacy or shadow endpoint.

**F-008** · `cert:unmapped:report-sandbox` · PQC-INV-01  
Cryptographic asset with no CALM mapping.  
Declared: not in model → Observed: unmapped-host-cert: ECDSA-P256 (certificate, subject CN=report-sandbox.toybank.example, expires 2027-01-15T00:00:00Z)  
Scanner could not map this asset to a node or relationship; triage ownership.

### Low (9)

**F-009** · `ci-cd-pipeline/artifact-signing-key` · PQC-INV-01  
Declared crypto asset not observed.  
Declared: ECDSA-P256 → Observed: no scan evidence  
Coverage gap: extend discovery (key-store export, code or config scan) to this asset.

**F-010** · `identity-service/jwt-signing-key` · PQC-INV-01  
Algorithm differs from declaration (different).  
Declared: ECDSA-P256 (ES256) → Observed: RSA-2048 (key, private-key, 2048 bits)  
declared ECDSA-P256, observed RSA-2048 (same protection class)

**F-011** · `records-archive/archive-integrity-signature` · PQC-INV-01  
Declared crypto asset not observed.  
Declared: RSA-2048 → Observed: no scan evidence  
Coverage gap: extend discovery (key-store export, code or config scan) to this asset.

**F-012** · `conn-cbom-vault` · PQC-TLS-01  
Declared connection not observed.  
Declared: TLS1.3, ECDHE-P256 → Observed: no scan evidence  
Coverage gap.

**F-013** · `conn-cicd-vault` · PQC-TLS-01  
Declared connection not observed.  
Declared: TLS1.3, ECDHE-P256 → Observed: no scan evidence  
Coverage gap.

**F-014** · `conn-identity-kycvendor` · PQC-3P-01  
Third-party link not observable.  
Declared: vendor-controlled → Observed: no scan evidence  
Crypto is controlled by kyc-vendor; obtain an attestation instead of a scan.

**F-015** · `conn-kms-cbom` · PQC-TLS-01  
Declared connection not observed.  
Declared: TLS1.3, ECDHE-P256 → Observed: no scan evidence  
Coverage gap.

**F-016** · `conn-payments-network` · PQC-3P-01  
Third-party link not observable.  
Declared: vendor-controlled → Observed: no scan evidence  
Crypto is controlled by payment-network; obtain an attestation instead of a scan.

**F-017** · `conn-siem-vault` · PQC-TLS-01  
Declared connection not observed.  
Declared: TLS1.3, ECDHE-P256 → Observed: no scan evidence  
Coverage gap.

### Info (3)

**F-018** · `kms/wrapping-keys` · PQC-KMS-01  
Algorithm differs from declaration (stronger).  
Declared: RSA-2048 → Observed: RSA-3072 (key, private-key, 3072 bits)  
RSA-3072 is larger than declared RSA-2048

**F-019** · `conn-gateway-ledger` · PQC-TLS-01  
Key-exchange differs from declaration (stronger).  
Declared: ECDHE-P256 → Observed: X25519+ML-KEM-768  
observed X25519+ML-KEM-768 offers more protection than declared ECDH-P256 (declared pqc-status: classical)

**F-020** · `conn-reporting-archive` · PQC-TLS-01  
Key-exchange differs from declaration (stronger).  
Declared: curve25519-sha256 → Observed: X25519+ML-KEM-768  
observed X25519+ML-KEM-768 offers more protection than declared X25519 (declared pqc-status: classical)

## Quantum exposure (migration priority, not drift)

- Key exchange across 25 connections: 16 classical, 3 hybrid, 0 post-quantum, 6 not observed
- Hybrid/PQC claims in the model: 1 verified, 0 contradicted, 0 unverified
- Observed asymmetric assets: 8 of 9 are quantum-vulnerable

**Harvest-now-decrypt-later priority** (high-HNDL data crossing a classical key exchange):

- `conn-trade-cdmstore` (treasury-trade-capture -> cdm-trade-store), observed
- `conn-reporting-cdmstore` (regulatory-reporting -> cdm-trade-store), observed
- `conn-ledger-archive` (core-ledger -> records-archive), observed

High-HNDL links already on hybrid/PQC key exchange: `conn-reporting-archive`

## Method and limits

- Declared values come from the CALM model (`declared-crypto-assets` and the `pqc-transport` control on each connection).
- Observed values come from CBOM `cryptographic-asset` components tagged with `calm:node-id`, `calm:relationship-id` and `calm:asset`.
- Untagged certificates, keys and protocols are reported as orphans; plain algorithm entries are catalogue data and are not reported on their own.
- Observer links (scanner probes) are excluded from coverage. Severity rules: weaker than declared, weak crypto, embedded keys = high; undeclared or orphan assets = medium; coverage gaps = low or medium; stronger than declared = info.
- A clean result means the model and the scan agree. It does not prove the scan found everything.
