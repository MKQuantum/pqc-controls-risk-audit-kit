# Post Quantum Cryptography Controls, Risk & Audit Resource Kit

<img width="1523" height="608" alt="image" src="https://github.com/user-attachments/assets/2a7ea1b9-9d75-4b1b-8222-60d70ade834d" />


A resource kit for assessing **post-quantum cryptography (PQC) readiness** through the risk, control, and audit lens that financial institutions and other enterprises already use. It provides a **Risk and Controls Matrix** mapped to established frameworks, and a complete **Audit Program** (engagement letter, request for information, audit procedures, and report template) so that Internal Audit, External Audit, and Boards can form an objective, independent view of quantum preparedness.

Produced by the **PQC Controls, Risk, and Audit Working Group**, a workstream of the Quantum Readiness Working Group (QRWG) of the [Canadian Forum for Digital Infrastructure Resilience (CFDIR)](https://ised-isde.canada.ca/site/spectrum-management-telecommunications/en/learn-more/committees-and-stakeholders/committees-and-councils/canadian-forum-digital-infrastructure-resilience-cfdir).

---

## Background

The PQC Controls, Risk, and Audit Working Group aims to align PQC risk and control domains with the frameworks, standards, and control environments that financial institutions (FIs) and other enterprises are already leveraging. Rather than asking organizations to adopt a new vocabulary, this workstream translates quantum risk into the language of their existing governance, risk, and compliance programs.

Doing so lets FIs and other enterprises better understand their **risk and control gaps**. It also equips their **Internal Auditors and External Auditor partners** to provide an objective, independent review of a company's preparedness for quantum risks, and to share their opinion as part of their **Audit Universe** and **Board responsibilities**.

## Guiding Question

Organizations already assure many technology and cyber risks through established three-lines-of-defence models, control frameworks, and audit cycles. Quantum risk is different in character: cryptography underpins the confidentiality, integrity, and availability of nearly every digital system, and the transition to quantum-safe cryptography is a long, multi-year, enterprise-wide effort that touches vendors, infrastructure, data, and process. The guiding question of this workstream is:

> **How can an organization's preparedness for quantum risk be assessed objectively and independently, using the risk, control, and audit frameworks it already has?**

In this context, "preparedness" is intentionally broad. It includes governance and accountability, cryptographic inventory and visibility, exposure of long-lived sensitive data, third-party and supply-chain dependencies, cryptographic agility, migration planning and execution, and the organization's ability to evidence all of the above to an auditor, a regulator, or a Board.

## Recent Developments – December 2026 Guidance

On 2 December 2026 the NSA advised organisations to **immediately accelerate** the transition to post-quantum cryptography, citing AI-company discoveries affecting some cryptography already in use, alongside the existing quantum threat. The same day, major technology companies (OpenAI, Anthropic, Cloudflare, Google and others) urged adoption of PQC “as soon as possible.” A parallel U.S. government statement assessed that the advances do not present an immediate and widespread threat, reinforcing the need for accelerated but measured action.

**Key near-term priorities from the NSA CSA** and how they map to this kit’s Risk and Controls Matrix:

| NSA Immediate Action | Related Risk Domain(s) in the Matrix |
|----------------------|--------------------------------------|
| Inventory cryptographic dependencies (TLS, IPsec, SSH, PKI, code signing, etc.) | Cryptographic and data asset governance – Incomplete cryptographic inventory |
| Move TLS services to TLS 1.3 + hybrid PQC where available | Cryptographic agility; Transport / TLS policy |
| Quantum-resistant firmware signatures & hardware roots of trust | Key management, PKI and identity – Key custody in hardware that can’t be upgraded |
| CNSA 2.0 in acquisitions & validated products | Strategy and Governance; Third-party and Supplier Management |
| Cryptographic agility (capacity for future algorithm updates) | Cryptographic agility |
| Track & report quantum-vulnerable systems | Risk management and compliance; Cryptographic inventory |

**Sources:** [NSA Press Release (2 Dec 2026)](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/) · NSA CSA “Immediate Actions to Push Toward Post-Quantum” · [Joint tech-company statements](https://www.cbc.ca/news/world/us-ai-tech-cryptography-joint-warning-9.7446062)

## Why a Controls, Risk and Audit Approach

A structured risk-and-controls approach is well-suited to this challenge because it turns an abstract, technical, long-horizon threat into something that boards, executives, and assurance functions can act on today. Specifically, it:

- **Meets organizations where they are.** Mapping PQC risk domains to frameworks such as COBIT, SOX, NIST Cybersecurity, and ISO means organizations can extend existing control libraries rather than build a parallel program.
- **Makes gaps visible and comparable.** A common matrix gives first, second, and third lines of defence a shared reference for identifying, assessing, and managing quantum risk.
- **Enables independent assurance.** Standardized audit documentation lets Internal and External Auditors scope, request evidence for, test, and report on quantum readiness consistently.
- **Prevents scope drift.** A clear engagement letter and RFI make sure auditors and auditees understand what is expected of each other before fieldwork begins.
- **Supports Board oversight.** A structured report gives Audit Committees and Boards an evidence-based opinion on preparedness and the deficiencies that need to be addressed.

<img width="880" height="449" alt="image" src="https://github.com/user-attachments/assets/07626fe3-b22b-4b92-be46-d055cc168a08" />


## Who this is for

| Audience | How they use this kit |
| --- | --- |
| **Security, Risk, Compliance, CISO, and IT Professionals** | Identify control gaps, prepare for audit, and prioritize remediation |
| **Internal Audit** | Scope and execute a quantum-readiness review; fold results into the Audit Universe and annual plan |
| **External Auditors / assurance partners** | Use a common set of procedures and evidence requests when providing independent opinions |
| **Boards and Audit Committees** | Understand preparedness level and hold management accountable for quantum risk |

## What's in this repository

The kit is organized as a set of reusable, adaptable templates. Each piece can be used on its own or together as an end-to-end assurance toolkit.

| Folder | What it is | Status |
| --- | --- | --- |
| [`risk-controls-matrix/`](./risk-controls-matrix) | The **Risk and Controls Matrix** (spreadsheet): PQC risk domains, control objectives, and control activities linked to common frameworks | Planned |
| [`audit-program/`](./audit-program) | **Audit Program documentation**: engagement letter, RFI, audit program, and audit report templates | In Progress |
| [`docs/`](./docs) | Methodology, risk domain definitions, framework mapping guide, glossary, and FAQ | Planned |
| [`slides/`](./slides) | Summary material from conferences, from the working group, or for Board briefings | In Progress |
| [`demo/`](./demo) | Everything you need to setup a Toy Bank and run a simulated audit on. | In Progress |

> Folder structure and deliverables are working-group drafts and may evolve as the workstream progresses.

## The deliverables

### 1. Risk and Controls Matrix

A structured tool, generally a spreadsheet, for **identifying, assessing, and managing** quantum-related risks. It links PQC risk domains to the controls and frameworks organizations already use (for example COBIT, SOX, NIST Cybersecurity, ISO, and others), so that gaps can be identified using existing control language.

An example Risk and Controls Matrix from KPMG, which was designed  as a guide for professionals to use when confronted with the increasing use of AI in organisations across different levels of maturity. The example can be found here:  https://assets.kpmg.com/content/dam/kpmgsites/uk/pdf/2018/09/ai-risk-and-controls-matrix.pdf

Another example. in a spreadsheet format, for Generative AI risk can be found [here](https://github.com/MKQuantum/pqc-controls-risk-audit-kit/blob/main/docs/GenAI%20Risk%20and%20Controls%20Matrix.xlsx)

Indicative structure:

- **Risk domain and risk ID**: for example governance and accountability, cryptographic inventory, data exposure ("harvest now, decrypt later"), third-party dependencies, cryptographic agility, migration program management, key management and PKI, and incident response
- **Risk description and inherent rating**
- **Control objective and control activity**, with control type (preventive, detective, corrective) and owner
- **Evidence / artifact** an auditor would expect to see
- **Framework references** (COBIT, SOX/COSO, NIST, ISO, and others)
- **Residual rating and gap assessment**

### 2. Audit Program Documentation

A set of four linked documents covering the audit lifecycle:

| Document | Purpose |
| --- | --- |
| **Audit Plan** (draft)| Outlines the scope of the audit review and ensures auditors and auditees clearly understand what is expected of each other. Guards against scope drift. An example based on a Generative AI review can be found [here](https://github.com/MKQuantum/pqc-controls-risk-audit-kit/blob/main/docs/Generative%20AI%20Audit%20Plan.docx)|
| **RFI (Request for Information)** | Lists the artifacts the auditors will request and the auditees will provide. |
| **Audit Program** | A structured list of audit procedures that auditors use to conduct the review. An example based on a Generative AI review can be found [here](https://github.com/MKQuantum/pqc-controls-risk-audit-kit/blob/main/docs/GenAI%20Audit%20Program.docx) |
| **Audit Report** | Provides an overview of the review and details any deficiencies or gaps that need to be addressed. |

```mermaid
flowchart LR
    M[Risk and Controls Matrix]
    A[Engagement Letter<br/>scope and expectations]
    B[RFI<br/>artifact requests]
    C[Audit Program<br/>procedures and testing]
    D[Audit Report<br/>findings and gaps]
    A --> B --> C --> D
    M -.-> A
    M -.-> C
    M -.-> D
```
### 3. Everything you need to Setup a Toy-Bank to run a Demo of the Resource Kit

Synthetic regulated bank described in FINOS CALM, ready for a Post-Quantum Cryptography (PQC) readiness review.

All data is synthetic. Nothing in this package is a real bank, a real compliance claim, or production evidence.

This package lets internal or external auditors practise (or demonstrate) a complete PQC readiness review against a realistic financial-services architecture. It supplies:

- A machine-readable architecture (CALM) that declares cryptographic intent.
- Control requirements mapped to the kit’s risk domains.
- Synthetic CDM trades (FINOS Common Domain Model) that exercise long-lived data exposure (HNDL).
- A declared-vs-observed crypto-diff tool that produces audit findings.
- A full set of audit-program documents (Plan, RFI, Program, Report) aligned with Institute of Internal Auditors (IIA) practice.

## Quick start

1. **Start with the matrix.** Open the Risk and Controls Matrix in [`risk-controls-matrix/`](./risk-controls-matrix) and identify which risk domains and framework mappings apply to your organization.
2. **Scope the review.** Adapt the draft Engagement Letter in [`audit-program/`](./audit-program) to agree scope, objectives, and responsibilities between auditors and auditees.
3. **Request evidence.** Issue the RFI so that auditees know which artifacts to prepare and auditors know what they will receive.
4. **Execute the procedures.** Use the Audit Program to test design and operating effectiveness of the relevant controls.
5. **Report.** Summarize results, deficiencies, and recommendations using the Audit Report template, and take them to management, the Audit Committee, and the Board.

New to the topic? Begin with the methodology overview in [`docs/`](./docs).

## Standards and Regulatory Alignment

The Risk and Controls Matrix is designed so that PQC risk and control domains can be traced to the frameworks, standards, and control environments already in place at FIs and other enterprises. Candidate framework references include:

| Framework / standard | Relevance |
| --- | --- |
| **COBIT** | IT governance and management objectives |
| **SOX / COSO** | Internal control over financial reporting and enterprise internal control |
| **NIST Cybersecurity Framework** | Cyber risk outcomes and control categories |
| **ISO/IEC 27001 / 27002** | Information security management and control catalogue |
| **Others (to be confirmed by the working group)** | For example NIST SP 800-53, sector and prudential regulatory guidance, and Internal Audit professional standards |

> The framework list above is indicative. Final mappings will be published in [`docs/`](./docs) alongside the matrix once reviewed by the working group.

## Ways of Working
The Working Group will use the following channels to track and organize work.

1. Group email distribution list: tbd
2. Meeting agenda and notes will be tracked and available in [GitHub Issues](https://github.com/MKQuantum/pqc-controls-risk-audit-kit/issues).  

## Related work

This kit complements other Quantum Readiness efforts that are happening across the Open Source and Scientific community.  

Including the [Open Quantum Safe Project](https://openquantumsafe.org) which supporting the transition to quantum-resistant cryptography and is part of the [Linux Foundation’s Post-Quantum Cryptography Alliance](https://pqca.org).

<img width="728" height="329" alt="image" src="https://github.com/user-attachments/assets/917e1571-dbf6-485a-ac67-a73f9d3e5339" />

The CFDIR Quantum Readiness Working Group contributed to the FS-ISAC report on [Timeline for Post Quantum Cryptographic Migration](https://www.fsisac.com/newsroom/fs-isac-urges-global-coordination-for-migration-to-post-quantum-cryptography-in-financial-services?utm_campaign=23725878-PQC&utm_content=348991661&utm_medium=social&utm_source=linkedin&hss_channel=lcp-152531).  As well as the Europol repot on [Prioritizing Post Quantum Cryptographic Migration Activities for Financial Services](https://www.europol.europa.eu/cms/sites/default/files/documents/Post-quantum-cryptography-report.pdf)

<img width="584" height="418" alt="image" src="https://github.com/user-attachments/assets/bbf55d4d-3f1b-45b3-9796-d460c40a1820" />

## About CFDIR and the Quantum Readiness Working Group

This work is produced for the [Canadian Forum for Digital Infrastructure Resilience (CFDIR)](https://ised-isde.canada.ca/site/spectrum-management-telecommunications/en/learn-more/committees-and-stakeholders/committees-and-councils/canadian-forum-digital-infrastructure-resilience-cfdir), and specifically for its **Quantum Readiness (QR) Working Group**.

The QR working group is responsible for creating guidelines and best practices documents, which are updated annually. These documents are important because quantum technologies are poised to play a major role in Canada's future, from its national security to its economic standing. While Canada is among the global leaders in quantum research, it nevertheless faces challenges in the adoption of these technologies as they approach market readiness. According to [Canada's National Quantum Strategy](https://ised-isde.canada.ca/site/national-quantum-strategy/en/canadas-national-quantum-strategy) (2022), the total economic impact of quantum technologies in Canada by 2025, including indirect and induced effects, was estimated at $533 million, with 1,100 jobs and $188.3 million in returns.

The materials created by the QR working group are designed to help critical infrastructure sectors plan and prepare for the transition of digital systems to standardized quantum-safe cryptographic technologies and solutions, in order to protect the confidentiality and integrity of their data and systems. Collaborative work through bodies such as the CFDIR will be critical in the years ahead to identify what needs to be done, and when, in order to get ready for a post-quantum world.

## Status

This is a **working-group draft**. The templates and mappings are intended as practical starting points to be adapted to each organization's risk appetite, control environment, and audit methodology. They are not legal, regulatory, financial, or professional audit advice, and do not represent the official position of the Government of Canada, ISED, or any participating organization.

## License

This work is dedicated to the public domain under [CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/) (see [`LICENSE`](./LICENSE)). To the extent possible under law, the contributors have waived all copyright and related or neighboring rights to the materials in this repository. You are free to copy, modify, distribute, and use the work, including for commercial purposes, without asking permission.

Attribution is not required, but it is appreciated. If you reuse or adapt the kit, consider citing it as:

> PQC Controls, Risk, and Audit Working Group, CFDIR Quantum Readiness Working Group. *PQC Controls, Risk & Audit Resource Kit.*

Please do not present adapted versions as endorsed by CFDIR or the working group.

## Contributing

Contributions from risk, control, audit, security, and quantum-readiness practitioners are welcome. See [`CONTRIBUTING.md`](./CONTRIBUTING.md). Issues and pull requests are encouraged. This kit is meant to be adapted, not just read. By contributing, you agree that your contributions are released under the same [CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/) dedication as the rest of the repository.

## Contact and acknowledgements

- **Working group lead(s):** [Name(s) / organization(s)]
- **Contributors:** [To be added]
- **Contact:** [Email or issue tracker link]
