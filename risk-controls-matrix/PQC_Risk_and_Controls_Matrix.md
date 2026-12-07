# PQC Risk and Controls Matrix

A structured view of Post-Quantum Cryptography (PQC) risks, recommended controls, inherent risk ratings, and mappings to major frameworks and regulations.

> **How to use this document**  
> - Use the [Table of Contents](#table-of-contents) to jump to any risk category.  
> - Each risk includes: description, control guidance, inherent risk, framework mappings, and a sample control artifact.  
> - Residual Risk is left blank for organisations to assess after implementing controls.  
> - Use the [Risk Rating Guide](#risk-rating-guide) below to understand and apply Inherent and Residual Risk scores consistently.

---

## Risk Rating Guide

The matrices below show how to determine **Inherent Risk** (Likelihood × Impact) and **Residual Risk** (Control Effectiveness × Inherent Risk). These ratings are aligned with CFDIR / MKQuantum PQC Risk & Controls Matrix, ISACA ERM, and IIA Standards.

![PQC Risk Rating Guide – Inherent & Residual Risk](PQC-Risk-Rating-Guide.png)

**How to score**

| Rating Type | How to determine it |
|-------------|---------------------|
| **Inherent Risk** | Combine Likelihood (1–5: Rare → Imminent) with Impact (1–5: Minor → Catastrophic). The intersection gives the Inherent rating (Very Low / Low / Moderate / High / Critical). |
| **Residual Risk** | Start with the Inherent Risk rating, then assess Control Effectiveness (1–5: Strong → Weak or Nonexistent). The intersection gives the Residual rating. Residual risk should normally be lower than Inherent risk when controls are effective. |

**Colour key**

| Colour | Rating |
|--------|--------|
| Dark green | Very Low |
| Light green | Low |
| Yellow | Moderate |
| Orange | High |
| Red | Critical |

> **Guidance:** Use Inherent Risk to prioritise work. Use Residual Risk after evaluating control design and operating effectiveness. Record both in the Risk & Controls Matrix.

---

## Table of Contents

- [Risk Rating Guide](#risk-rating-guide)
1. [Strategy and Governance](#1-strategy-and-governance)
2. [People and Knowledge Management](#2-people-and-knowledge-management)
3. [Third-party and Supplier Management](#3-third-party-and-supplier-management)
4. [Risk Management and Compliance](#4-risk-management-and-compliance)
5. [Cryptographic and Data Asset Governance](#5-cryptographic-and-data-asset-governance)
6. [Enterprise Architecture and Cryptographic Agility](#6-enterprise-architecture-and-cryptographic-agility)
7. [Migration Programme and Solution Delivery](#7-migration-programme-and-solution-delivery)
8. [Key Management, PKI and Identity](#8-key-management-pki-and-identity)
9. [Security Monitoring and Incident Response](#9-security-monitoring-and-incident-response)
10. [IT Operations, Change and Resilience](#10-it-operations-change-and-resilience)

---

## 1. Strategy and Governance

### 1.1 Lack of a Quantum Readiness Strategy

| Field | Detail |
|-------|--------|
| **Risk Description** | Without a defined strategy and roadmap for the threat from cryptographically relevant quantum computers (CRQCs), migration to PQC becomes reactive and uncoordinated. It is likely to cost more than a planned multi-year transition and can leave long-lived sensitive data and critical services exposed. *(GSMA §1.1; Deloitte GV.RM-03)* |
| **Control Description** | Establish and maintain an enterprise-wide Quantum Readiness Strategy and multi-year PQC migration roadmap. The strategy should define scope, objectives, milestones, dependencies, funding requirements, accountable owners and target completion dates. It should include cryptographic discovery, risk assessment, prioritised remediation, crypto-agility and ongoing monitoring, with periodic reviews to reflect changes in quantum capabilities, standards and organisational technology. |
| **Inherent Risk** | **High** |
| **Sample Control Artifact** | Board-approved Quantum Readiness Strategy & multi-year roadmap (version-controlled PDF) + recent board/EXCO minutes showing review and funding decisions. |

**Framework Mappings**

| Framework | Reference |
|-----------|-----------|
| OSFI | B-13 P2 (Technology & cyber strategy); Quantum Readiness Bulletin |
| COBIT | APO01 (Managed I&T Management Framework); APO02 (Managed Strategy) |
| ISO 27001 | A.5.1 (Policies for information security); Clause 6 (Planning) |
| NIST CSF | GV.RM-03 (Risk management processes established); ID.GV (Cybersecurity policy established) |
| Canadian / US / EU | DORA Art. 5–6 (ICT risk framework ownership); CCCS ITSAP.00.017 (Quantum threat prep) |
| PCI-DSS | Req. 12.1 (Establish and maintain security policy) |

---

### 1.2 Strategy not Aligned to Mission and Risk Appetite

| Field | Detail |
|-------|--------|
| **Risk Description** | PQC effort that isn’t tied to the organisation’s mission, critical services and risk appetite can concentrate investment on low-impact systems while the assets the business depends on most remain vulnerable. *(Deloitte GV.OC-01, GV.RM-02)* |
| **Control Description** | Define quantum risk management objectives in alignment with organisational mission, business priorities, critical services and established risk appetite. Use business impact, data sensitivity, confidentiality requirements, system criticality and operational dependencies to guide investment and migration priorities. Document risk tolerance and establish escalation and approval thresholds for exceptions and residual risks. |
| **Inherent Risk** | **High** |
| **Sample Control Artifact** | Strategy document section mapping quantum risk objectives to enterprise risk appetite statement; risk tolerance thresholds and exception log. |

**Framework Mappings**

| Framework | Reference |
|-----------|-----------|
| OSFI | B-13 P2 (Strategy); P3 (Risk management framework & appetite) |
| COBIT | APO02 (Managed Strategy); APO12 (Managed Risk) |
| ISO 27001 | A.5.1 (Policies for information security); Clause 6.1 (Actions to address risks) |
| NIST CSF | GV.OC-01 (Mission informs cybersecurity risk management); GV.RM-02 (Risk appetite determined) |
| Canadian / US / EU | DORA Art. 5 (Management body defines ICT risk framework); OSFI Corporate Governance |
| PCI-DSS | Req. 12.1.1 (Security policy reviewed at least annually) |

---

### 1.3 Policies not Updated for Quantum Risk

| Field | Detail |
|-------|--------|
| **Risk Description** | Security, procurement and development policies that ignore PQC and crypto-agility, or aren’t revised as standards emerge, allow new quantum-vulnerable systems to keep entering the estate. *(Deloitte GV.PO-01, GV.PO-02)* |
| **Control Description** | Review and update information security, cryptographic, enterprise architecture, software development, procurement and technology lifecycle policies to explicitly address quantum risk. Define approved cryptographic algorithms, PQC adoption requirements, crypto-agility standards, algorithm deprecation criteria and security review requirements. Establish a formal policy review cycle to incorporate evolving standards and regulatory guidance. |
| **Inherent Risk** | **High** |
| **Sample Control Artifact** | Current Information Security / Cryptographic Policy (with version history and approval) explicitly referencing approved algorithms, PQC adoption and crypto-agility requirements. |

**Framework Mappings**

| Framework | Reference |
|-----------|-----------|
| OSFI | B-13 3.2.2 (Strong cryptographic technologies); P3 (Risk framework) |
| COBIT | APO01 (Managed I&T Management Framework) |
| ISO 27001 | A.5.1 (Policies for information security); A.8.24 (Use of cryptography) |
| NIST CSF | GV.PO-01 (Cybersecurity policy established); GV.PO-02 (Policy reviewed and updated) |
| Canadian / US / EU | DORA RTS Art. 6 (Encryption & cryptographic controls policy); CCCS PQC guidance |
| PCI-DSS | Req. 12.1 (Security policy); 3.5 / 4.1 (Cryptographic key & transmission protection) |

---

### 1.4 No Executive Ownership or Board Visibility

| Field | Detail |
|-------|--------|
| **Risk Description** | Where quantum risk has no named executive owner and little board awareness, accountability is unclear and competing initiatives emerge. Decisions on funding, priorities and risk acceptance stall or are taken without the right authority. *(GSMA §1.1; Deloitte GV.RR-01, GV.RM-04)* |
| **Control Description** | Assign a designated executive accountable for quantum readiness and establish clear roles and responsibilities across technology, cybersecurity, enterprise risk, procurement and business functions. Provide regular reporting to executive leadership and the board on quantum risk exposure, migration progress, programme funding, significant dependencies, exceptions and residual risk. |
| **Inherent Risk** | **High** |
| **Sample Control Artifact** | RACI / accountability matrix naming executive owner; latest board cyber risk report pack containing quantum/PQC status dashboard. |

**Framework Mappings**

| Framework | Reference |
|-----------|-----------|
| OSFI | B-13 P1 (Accountability – named senior officers & board reporting) |
| COBIT | EDM01 (Ensured Governance Framework Setting); APO01 (Managed I&T Management Framework) |
| ISO 27001 | Clause 5.1 (Leadership and commitment); Clause 5.3 (Roles, responsibilities, authorities) |
| NIST CSF | GV.RR-01 (Leadership accountable for cybersecurity risk); GV.RM-04 (Risk outcomes reviewed) |
| Canadian / US / EU | DORA Art. 5 (Management body ultimate responsibility); OSFI Corporate Governance |
| PCI-DSS | Req. 12.4 (Executive management responsibility for security program) |

---

### 1.5 Fragmented Cryptographic Governance

| Field | Detail |
|-------|--------|
| **Risk Description** | Without a central, cross-functional body such as a Cryptography Centre of Excellence, responsibility for cryptographic policy, key and certificate management and migration is spread across teams. The result is inconsistent standards and duplicated or missed work. *(GSMA §3.1; Deloitte GV.RM-05)* |
| **Control Description** | Establish a Cryptography Centre of Excellence (CCoE), or equivalent cross-functional governance structure, to coordinate cryptographic risk management and PQC migration. Define central ownership for cryptographic standards, architecture, inventory, key and certificate management, supplier requirements and migration oversight. Establish consistent processes, reporting, technical guidance and decision-making authority across the organisation. |
| **Inherent Risk** | **High** |
| **Sample Control Artifact** | Cryptography Centre of Excellence (CCoE) charter, terms of reference, membership list and recent meeting minutes/actions. |

**Framework Mappings**

| Framework | Reference |
|-----------|-----------|
| OSFI | B-13 P1 (Accountability); P3 (Coordinated risk management framework) |
| COBIT | APO01 (Managed I&T Management Framework); APO13 (Managed Security) |
| ISO 27001 | A.5.1 (Policies for information security); A.8.24 (Use of cryptography) |
| NIST CSF | GV.RM-05 (Cybersecurity risk management coordinated across organization) |
| Canadian / US / EU | DORA Art. 6 (Documented ICT risk management framework); CCCS |
| PCI-DSS | Req. 12.4 (Assign responsibility for information security) |

---

## 2. People and Knowledge Management

### 2.1 Insufficient Quantum and Cryptography Skills

| Field | Detail |
|-------|--------|
| **Risk Description** | A shortage of people who can interpret quantum threat guidance, assess cryptographic exposure and integrate PQC into systems, protocols and products delays assessment and migration. It also creates dependence on a few individuals or external parties. *(GSMA §1.1, §5.2.3.1)* |
| **Control Description** | Establish a quantum readiness training and capability development programme for security architects, cryptographers, developers, infrastructure teams, risk professionals and procurement personnel. Define required competencies, provide role-specific training and practical exercises, and maintain access to specialist expertise. Periodically assess skills gaps and address them through recruitment, professional development, industry collaboration or specialist third-party support. |
| **Inherent Risk** | **Medium** |
| **Sample Control Artifact** | Skills matrix / competency assessment for crypto/PQC roles; training completion records and specialist engagement contracts. |

**Framework Mappings**

| Framework | Reference |
|-----------|-----------|
| OSFI | B-13 P1 (Adequate structure and resources) |
| COBIT | APO07 (Managed Human Resources) |
| ISO 27001 | A.6.3 (Information security awareness, education and training); A.7.2 (Terms and conditions of employment) |
| NIST CSF | PR.AT (Awareness and training) |
| Canadian / US / EU | DORA Art. 13 (ICT security awareness & digital operational resilience training); CCCS |
| PCI-DSS | Req. 12.6 (Security awareness program) |

---

### 2.2 Low Awareness and Misjudged Scope of the Threat

| Field | Detail |
|-------|--------|
| **Risk Description** | Architects, developers, procurement staff and business owners who don’t understand the quantum risk keep buying and building technology that relies on vulnerable cryptography. Misunderstanding which cryptography is affected also distorts investment. Public-key schemes such as RSA and elliptic-curve are fundamentally exposed, while symmetric cryptography and hash functions are affected far less. *(Deloitte PR.AT, GV.RM-04; GSMA §5.2.3.2)* |
| **Control Description** | Implement an organisation-wide quantum risk awareness programme explaining the capabilities and limitations of quantum computing, the implications for current cryptography and the distinction between vulnerable public-key algorithms and the comparatively less affected symmetric cryptography and hash functions. Incorporate quantum risk into security awareness, architecture reviews, software development training and procurement processes. |
| **Inherent Risk** | **Medium** |
| **Sample Control Artifact** | Completed quantum risk awareness training module records (LMS report) and sample architecture/procurement review checklists that include quantum questions. |

**Framework Mappings**

| Framework | Reference |
|-----------|-----------|
| OSFI | B-13 P14 (Identify – threat awareness); Quantum Bulletin |
| COBIT | APO07 (Managed Human Resources) |
| ISO 27001 | A.6.3 (Information security awareness, education and training) |
| NIST CSF | PR.AT (Awareness and training); GV.RM-04 (Risk outcomes reviewed) |
| Canadian / US / EU | CCCS ITSAP.00.017 (Educate on quantum threat & HNDL); DORA Art. 13 (Awareness & training) |
| PCI-DSS | Req. 12.6 (Security awareness program for all personnel) |

---

### 2.3 Outdated Threat and Timeline Assumptions

| Field | Detail |
|-------|--------|
| **Risk Description** | If estimates of when a CRQC and capable threat actors will exist, and of the state of PQC standards, aren’t refreshed, priorities and migration timelines rest on stale assumptions. *(GSMA §3.2, §4.1.1; Deloitte ID.RA-02)* |
| **Control Description** | Establish a process for continuously monitoring developments in quantum computing, cryptanalysis, PQC standards, threat intelligence and regulatory guidance. Assign responsibility for evaluating new information and periodically reassessing assumptions about CRQC timelines, adversary capabilities, harvest-now-decrypt-later threats and algorithm security. Update the quantum risk assessment, migration priorities and roadmap when material developments occur. |
| **Inherent Risk** | **Medium** |
| **Sample Control Artifact** | Threat intelligence briefing pack or CRQC timeline assessment (dated) with evidence of periodic refresh and impact on the roadmap. |

**Framework Mappings**

| Framework | Reference |
|-----------|-----------|
| OSFI | Quantum Readiness Bulletin / Phases & Timelines (monitor CRQC developments) |
| COBIT | APO12 (Managed Risk) |
| ISO 27001 | A.5.7 (Threat intelligence); Clause 6.1 (Risk assessment kept current) |
| NIST CSF | ID.RA-02 (Cyber threat intelligence received and used) |
| Canadian / US / EU | DORA Art. 13 (Learning & continuous improvement); CCCS / NIST PQC timelines |
| PCI-DSS | Req. 12.1.1 (Policy review at least annually / when environment changes) |

---

### 2.4 Cryptography-related Roles Insufficiently Protected

| Field | Detail |
|-------|--------|
| **Risk Description** | Staff and contractors who know the organisation’s cryptographic estate and its weaknesses may not be vetted or classified as sensitive, which raises insider and social-engineering exposure. *(Deloitte GV.RR-04)* |
| **Control Description** | Identify personnel and contractors with privileged access to cryptographic infrastructure, keys, certificates, cryptographic inventories and sensitive vulnerability information. Apply appropriate personnel screening, role-based access controls, least-privilege principles, segregation of duties, privileged activity monitoring and periodic access reviews. Include cryptography-related responsibilities in personnel security and contractor offboarding procedures. |
| **Inherent Risk** | **Medium** |
| **Sample Control Artifact** | HR / personnel security screening records for crypto-privileged roles; privileged access review reports and segregation-of-duties matrix. |

**Framework Mappings**

| Framework | Reference |
|-----------|-----------|
| OSFI | B-13 3.2.7 (Identity & access management, privileged access) |
| COBIT | DSS05 (Managed Security Services – roles, privileges, monitoring) |
| ISO 27001 | A.5.15 (Access control); A.5.18 (Access rights); A.8.2 (Privileged access rights) |
| NIST CSF | GV.RR-04 (Cybersecurity roles coordinated); PR.AA (Identity management, authentication & access control) |
| Canadian / US / EU | DORA Art. 9(4) (Strong authentication & protection of cryptographic keys); PIPEDA |
| PCI-DSS | Req. 7 (Restrict access by business need-to-know); Req. 8 (Identify users and authenticate access) |

---

### 2.5 Lessons and Decisions not Captured

| Field | Detail |
|-------|--------|
| **Risk Description** | If results from discovery, pilots, testing and risk decisions aren’t documented and fed back into the programme, improvements are missed and knowledge is lost when people move on. *(Deloitte ID.IM, GV.OV)* |
| **Control Description** | Establish a central repository for quantum risk assessments, cryptographic discovery results, architecture decisions, migration plans, pilot outcomes, testing evidence, exceptions and risk acceptance decisions. Define documentation ownership, version control and review requirements. Conduct post-implementation reviews and incorporate lessons learned into programme standards, policies, training and future migration activities. |
| **Inherent Risk** | **Low** |
| **Sample Control Artifact** | Central repository extract (SharePoint/Confluence) showing risk decisions, pilot outcomes, exceptions and lessons-learned log with owners and dates. |

**Framework Mappings**

| Framework | Reference |
|-----------|-----------|
| OSFI | B-13 P3 (Monitoring, reporting & continuous improvement) |
| COBIT | MEA01 (Monitored, Evaluated and Assessed Performance); APO11 (Managed Quality) |
| ISO 27001 | Clause 9 (Performance evaluation); Clause 10 (Improvement) |
| NIST CSF | ID.IM (Improvements identified from evaluations); GV.OV (Outcomes reviewed) |
| Canadian / US / EU | DORA Art. 13 (Lessons learned from ICT incidents and testing) |
| PCI-DSS | Req. 12.10.6 (Review and update incident response plan from lessons learned) |

---

## 3. Third-party and Supplier Management

### 3.1 Unknown Supplier Quantum Readiness

| Field | Detail |
|-------|--------|
| **Risk Description** | Suppliers such as software, cloud, hardware, device and managed-service providers may have no PQC roadmap, or may embed CRQC-vulnerable cryptography in their products (e.g. HSMs, PKI, firmware). If they can’t migrate, the organisation depends on a fix it doesn’t control. *(GSMA §5.2.3.4; Deloitte GV.SC-04)* |
| **Control Description** | Establish a supplier quantum readiness assessment process covering technology, software, hardware, cloud, telecommunications, managed services and cryptographic service providers. Require suppliers to disclose their PQC readiness, cryptographic dependencies, migration roadmaps, product lifecycle commitments and support for crypto-agility. Incorporate quantum readiness into supplier onboarding, periodic assessments, risk classification and ongoing performance reviews. |
| **Inherent Risk** | **High** |
| **Sample Control Artifact** | Completed supplier quantum readiness questionnaire / assessment scorecard and evidence of incorporation into vendor risk rating. |

**Framework Mappings**

| Framework | Reference |
|-----------|-----------|
| OSFI | B-10 (Third-party risk management); B-13 (Technology risk extends to third parties) |
| COBIT | APO10 (Managed Vendors) |
| ISO 27001 | A.5.19–A.5.22 (Information security in supplier relationships) |
| NIST CSF | GV.SC-04 (Suppliers known and prioritized by criticality) |
| Canadian / US / EU | DORA Art. 28–30 (ICT third-party risk, register, contractual terms); OSFI B-10 |
| PCI-DSS | Req. 12.8 (Maintain and implement policies for service providers) |

---

### 3.2 No Visibility of Third-party Cryptography

| Field | Detail |
|-------|--------|
| **Risk Description** | Without cryptographic bills of materials (CBOMs), supplier attestations and a clear shared-responsibility model, the organisation can’t build a complete inventory across SaaS, cloud and outsourced services. *(Deloitte GV.SC-02, GV.SC-05, Appendix A; GSMA §5.4)* |
| **Control Description** | Require suppliers and service providers to provide Cryptographic Bills of Materials (CBOMs), cryptographic inventories or equivalent evidence identifying algorithms, protocols, libraries, key management dependencies and relevant cryptographic components. Maintain visibility of cryptography used in outsourced services, SaaS, cloud platforms and embedded products. Define shared-responsibility arrangements and integrate supplier information into the organisation's central cryptographic inventory. |
| **Inherent Risk** | **High** |
| **Sample Control Artifact** | Supplier CBOM / cryptographic inventory submission (or attestation) integrated into the organisation’s central inventory tool screenshot. |

**Framework Mappings**

| Framework | Reference |
|-----------|-----------|
| OSFI | B-10 (Visibility into third-party technology & cyber risk); Quantum Bulletin (vendor engagement) |
| COBIT | APO10 (Managed Vendors) |
| ISO 27001 | A.5.19–A.5.22 (Supplier relationships); A.8.24 (Use of cryptography) |
| NIST CSF | GV.SC-02 (Cybersecurity roles for suppliers established); GV.SC-05 (Requirements in contracts) |
| Canadian / US / EU | DORA Art. 28 (Register of information on ICT third-party providers); CCCS (CBOM) |
| PCI-DSS | Req. 12.8.1–12.8.3 (List of service providers and written agreements) |

---

### 3.3 Contracts Silent on Quantum Risk

| Field | Detail |
|-------|--------|
| **Risk Description** | Agreements that don’t require readiness plans, timely reporting of cryptographic compromise or obligations that survive termination leave the organisation holding exposure and liability it cannot recover. *(Deloitte GV.SC-05, GV.SC-06, GV.SC-10)* |
| **Control Description** | Incorporate quantum readiness and cryptographic resilience requirements into supplier contracts, procurement agreements and service-level agreements. Include obligations for cryptographic inventory disclosure, PQC migration planning, support for approved standards, vulnerability notification, security incident reporting, interoperability testing and ongoing maintenance. Define accountability, remediation timelines, audit rights, business continuity obligations and appropriate data protection and transition requirements upon contract termination. |
| **Inherent Risk** | **High** |
| **Sample Control Artifact** | Sample executed contract / addendum containing PQC readiness, incident notification, audit rights and exit/transition clauses. |

**Framework Mappings**

| Framework | Reference |
|-----------|-----------|
| OSFI | B-10 (Contractual requirements for security, incident reporting, exit & transition) |
| COBIT | APO10 (Managed Vendors) |
| ISO 27001 | A.5.20–A.5.22 (Security within supplier agreements; monitoring; changes) |
| NIST CSF | GV.SC-05 (Requirements incorporated into contracts); GV.SC-06 / GV.SC-10 (Supplier performance & risk review) |
| Canadian / US / EU | DORA Art. 30 (Mandatory contractual provisions for ICT services); OSFI B-10 |
| PCI-DSS | Req. 12.8.2 (Written agreements acknowledging responsibility for cardholder data security) |

---

## 4. Risk Management and Compliance

### 4.1 Quantum Risk not Integrated into Enterprise Risk Management

| Field | Detail |
|-------|--------|
| **Risk Description** | Treated as a technical issue outside enterprise risk management (ERM) and risk registers, quantum risk isn’t consistently prioritised, tracked or reported to leadership. *(GSMA §1.1; Deloitte GV.RM-03)* |
| **Control Description** | Incorporate quantum-related cryptographic risks into the enterprise risk management framework, cybersecurity risk register and established risk assessment processes. Define consistent risk identification, assessment, scoring, treatment, escalation and reporting procedures. Assign accountable risk owners and ensure quantum risk exposure is periodically reviewed alongside other strategic, operational, technology and cybersecurity risks. |
| **Inherent Risk** | **High** |
| **Sample Control Artifact** | Enterprise risk register extract showing quantum/cryptographic risk entries with owners, scores, treatment and reporting to risk committee. |

**Framework Mappings**

| Framework | Reference |
|-----------|-----------|
| OSFI | B-13 P3 (Technology & cyber risk integrated with enterprise risk management) |
| COBIT | APO12 (Managed Risk); EDM03 (Ensured Risk Optimisation) |
| ISO 27001 | Clause 6.1 (Actions to address risks and opportunities); A.5.4 (Management responsibilities) |
| NIST CSF | GV.RM-03 (Risk management processes established and agreed) |
| Canadian / US / EU | DORA Art. 5–6 (ICT risk part of overall risk management); OSFI E-21 (Operational Risk) |
| PCI-DSS | Req. 12.2 (Implement a risk assessment process) |

---

### 4.2 Flawed Prioritisation Methodology

| Field | Detail |
|-------|--------|
| **Risk Description** | Methods that ignore data shelf life, system criticality, migration lead time and the business impact of a compromise can misrank assets. For example, a critical service whose data has little long-term sensitivity may be rated low risk because the threat seems distant, even though forged authentication or loss of availability would be severe. *(GSMA §3.4, §4.1.2; Deloitte GV.RM-06)* |
| **Control Description** | Implement a documented, risk-based prioritisation methodology that considers data sensitivity, confidentiality shelf life, system criticality, cryptographic vulnerability, exposure, migration complexity, implementation lead time and business impact. Assess both store-now-decrypt-later threats and future quantum-enabled attacks against confidentiality, integrity, authenticity and availability. Use the results to rank assets, determine treatment urgency and allocate migration resources proportionately. |
| **Inherent Risk** | **Medium** |
| **Sample Control Artifact** | Documented prioritisation methodology (data shelf-life, criticality, lead time) and resulting ranked migration backlog / heat map. |

**Framework Mappings**

| Framework | Reference |
|-----------|-----------|
| OSFI | B-13 (Risk-based approach proportional to size, complexity & risk profile) |
| COBIT | APO12 (Managed Risk) |
| ISO 27001 | Clause 6.1.2 (Information security risk assessment) |
| NIST CSF | GV.RM-06 (Consistent methodology for assessing and managing cybersecurity risk) |
| Canadian / US / EU | DORA Art. 4 (Proportionality principle); OSFI risk-based supervisory approach |
| PCI-DSS | Req. 12.2 (Formal risk assessment identifying critical assets and threats) |

---

### 4.3 Regulatory, Contractual and Sector-specific Non-compliance

| Field | Detail |
|-------|--------|
| **Risk Description** | Obligations on quantum-safe security are emerging unevenly across jurisdictions and sectors. Existing data protection, cybersecurity, resilience and contractual duties already apply to the data at stake. Failing to track them risks fines, loss of customer trust and a weaker position after any breach. *(GSMA §3.4; Deloitte GV.OC-03)* |
| **Control Description** | Establish a process to identify, monitor and assess applicable legal, regulatory, industry, privacy, cybersecurity and contractual obligations relevant to cryptographic resilience and PQC migration. Map applicable requirements to internal policies, technical standards and control objectives. Periodically review compliance, retain supporting evidence and update requirements as relevant standards, regulatory expectations and contractual obligations evolve. |
| **Inherent Risk** | **High** |
| **Sample Control Artifact** | Regulatory obligations register mapped to PQC/crypto controls with compliance evidence and last review date. |

**Framework Mappings**

| Framework | Reference |
|-----------|-----------|
| OSFI | B-13 / B-10 / E-13 (Regulatory compliance management) |
| COBIT | MEA03 (Monitored, Evaluated and Assessed Compliance with External Requirements) |
| ISO 27001 | A.5.31 (Legal, statutory, regulatory and contractual requirements); Clause 4.2 (Needs of interested parties) |
| NIST CSF | GV.OC-03 (Legal, regulatory and contractual requirements understood and managed) |
| Canadian / US / EU | PIPEDA; DORA; NIS2; sector-specific rules |
| PCI-DSS | Req. 12.1 / 12.8 / 12.10 (Policy, third-party and incident requirements supporting compliance) |

---

### 4.4 Residual Risk not Identified or Monitored

| Field | Detail |
|-------|--------|
| **Risk Description** | After mitigation through acceptance, reduction or transfer, remaining risk is left unassessed and unmonitored, so the organisation overestimates how well it is protected. *(GSMA §3.6)* |
| **Control Description** | Require formal reassessment and documentation of residual quantum risk following each mitigation, acceptance, transfer or avoidance decision. Assign an accountable risk owner, document the rationale and approval authority, and define monitoring requirements, review dates, risk thresholds and escalation triggers. Reassess accepted residual risks when threat intelligence, technology, standards or business circumstances materially change. |
| **Inherent Risk** | **Medium** |
| **Sample Control Artifact** | Risk acceptance / residual risk form with approval signature, monitoring triggers and next review date. |

**Framework Mappings**

| Framework | Reference |
|-----------|-----------|
| OSFI | B-13 P3 (Risk treatment, residual risk, monitoring and reporting) |
| COBIT | APO12 (Managed Risk) |
| ISO 27001 | Clause 6.1.3 (Information security risk treatment); Clauses 8.2 / 8.3 (Risk assessment & treatment) |
| NIST CSF | ID.RA (Risk assessment including residual); GV.RM (Risk management strategy) |
| Canadian / US / EU | DORA Art. 6 (Continuous monitoring of ICT risk and residual exposure); OSFI risk reporting |
| PCI-DSS | Req. 12.2 (Risk assessment includes residual risk and mitigation strategies) |

---

## 5. Cryptographic and Data Asset Governance

### 5.1 Incomplete Cryptographic Inventory

| Field | Detail |
|-------|--------|
| **Risk Description** | Without an accurate inventory of where cryptography is used (algorithms, protocols, keys, certificates, embedded and third-party), the organisation can’t scope, prioritise or plan migration, and may miss vulnerable assets entirely. *(GSMA §3.3.2; Deloitte ID.AM-01, ID.AM-02)* |
| **Control Description** | Establish and maintain a central cryptographic inventory covering enterprise applications, infrastructure, networks, databases, endpoints, cloud services, embedded systems and third-party products. Record cryptographic algorithms, protocols, libraries, keys, certificates, cryptographic dependencies, asset owners, locations, business criticality and lifecycle information. Use automated discovery tools where feasible and supplement them with manual assessments, supplier CBOMs and architecture reviews. |
| **Inherent Risk** | **High** |
| **Sample Control Artifact** | Cryptographic inventory / CBOM report (or tool dashboard screenshot) showing coverage %, last discovery scan and asset owners. |

**Framework Mappings**

| Framework | Reference |
|-----------|-----------|
| OSFI | B-13 P5 (Current inventory of technology assets); Quantum Bulletin (cryptographic inventory) |
| COBIT | BAI09 (Managed Assets) |
| ISO 27001 | A.5.9 (Inventory of information and other associated assets); A.8.24 (Use of cryptography) |
| NIST CSF | ID.AM-01 (Physical devices and systems inventoried); ID.AM-02 (Software platforms and applications inventoried) |
| Canadian / US / EU | DORA Art. 8 (Identification and classification of ICT assets); CCCS |
| PCI-DSS | Req. 12.5.1 (Maintain inventory of system components in scope) |

---

### 5.2 Data Longevity not Assessed (Store-Now-Decrypt-Later Exposure)

| Field | Detail |
|-------|--------|
| **Risk Description** | If the organisation doesn’t know how long each dataset must stay confidential, it can’t identify data captured today that a CRQC could decrypt later. That is a present risk for health records, insurance and financial contracts, intellectual property and personal data, and it also leaves no basis for deciding what to protect first. Data already harvested can’t be re-protected. *(GSMA §3.2.1, §3.3.1, §5.5; Deloitte ID.AM-07)* |
| **Control Description** | Establish a data classification and retention assessment process that identifies sensitive information requiring confidentiality beyond the anticipated availability of a CRQC. Record data sensitivity, confidentiality shelf life, retention periods, storage locations, encryption mechanisms and associated cryptographic dependencies. Prioritise long-lived sensitive information for migration to quantum-resistant protection, considering both current interception risks and future decryption capabilities. |
| **Inherent Risk** | **High** |
| **Sample Control Artifact** | Data classification & retention assessment report identifying long-lived sensitive datasets and associated cryptographic protection status. |

**Framework Mappings**

| Framework | Reference |
|-----------|-----------|
| OSFI | Quantum Readiness Bulletin (Assess HNDL exposure; prioritise long-lived sensitive data) |
| COBIT | APO12 (Managed Risk) |
| ISO 27001 | A.5.12 (Classification of information); A.8.24 (Use of cryptography) |
| NIST CSF | ID.AM-07 (Data prioritized based on classification, criticality and business value) |
| Canadian / US / EU | CCCS ITSAP.00.017 (Identify long confidentiality shelf life); PIPEDA; DORA RTS Art. 6 |
| PCI-DSS | Req. 3.2 / 3.5 (Protect stored account data; cryptographic key management) |

---

### 5.3 Inventory Becomes Outdated

| Field | Detail |
|-------|--------|
| **Risk Description** | Manual, point-in-time inventories drift as systems change, so decisions rest on a stale picture. Continuous discovery and CBOMs are needed to keep it current. *(GSMA §3.2.4; Deloitte ID.AM-02)* |
| **Control Description** | Implement continuous or periodically scheduled cryptographic discovery and inventory reconciliation. Integrate discovery with configuration management, asset management, software composition analysis, change management and procurement processes. Establish automated detection of new, modified, deprecated or unauthorised cryptographic implementations and require asset owners to validate inventory accuracy at defined intervals. |
| **Inherent Risk** | **Medium** |
| **Sample Control Artifact** | Automated discovery job log / CMDB reconciliation report showing recent scan results and exception follow-up. |

**Framework Mappings**

| Framework | Reference |
|-----------|-----------|
| OSFI | B-13 P5 (Inventory kept current; continuous or periodic reconciliation) |
| COBIT | BAI09 (Managed Assets) |
| ISO 27001 | A.5.9 (Inventory of information and other associated assets – maintained) |
| NIST CSF | ID.AM-02 (Software platforms and applications inventoried – kept current) |
| Canadian / US / EU | DORA Art. 8 (Keep ICT asset records up to date); CCCS |
| PCI-DSS | Req. 12.5.1 (Inventory maintained and updated) |

---

### 5.4 Data Assumed Destroyed Remains at Risk

| Field | Detail |
|-------|--------|
| **Risk Description** | Data “erased” by destroying keys protected with quantum-vulnerable cryptography may still be recoverable if encrypted copies were retained or harvested. *(Deloitte PR.DS)* |
| **Control Description** | Establish secure data sanitisation and cryptographic erasure procedures that verify the destruction of all relevant encryption keys, key backups, replicas and recovery copies. Assess whether encrypted data copies may have been retained, replicated or previously exfiltrated and whether the underlying encryption is quantum-vulnerable. Do not treat key destruction alone as sufficient evidence of irreversible data destruction where historical encrypted copies may remain accessible. |
| **Inherent Risk** | **High** |
| **Sample Control Artifact** | Cryptographic erasure / key destruction certificate plus assessment that no recoverable encrypted copies remain. |

**Framework Mappings**

| Framework | Reference |
|-----------|-----------|
| OSFI | B-13 (Secure disposal of technology assets and data; key management lifecycle) |
| COBIT | DSS05 (Managed Security Services) |
| ISO 27001 | A.8.10 (Information deletion); A.8.24 (Use of cryptography – key destruction) |
| NIST CSF | PR.DS (Data security – data-at-rest protection and secure disposal) |
| Canadian / US / EU | PIPEDA (Secure destruction of personal information); DORA / data protection erasure rules |
| PCI-DSS | Req. 3.1 / 9.8 (Secure deletion of cardholder data; media destruction) |

---

## 6. Enterprise Architecture and Cryptographic Agility

### 6.1 Lack of Cryptographic Agility

| Field | Detail |
|-------|--------|
| **Risk Description** | Cryptography that is hard-coded or embedded, and can’t be replaced quickly and cheaply, turns every future algorithm or protocol change into a major, disruptive migration. *(GSMA §2.2; Deloitte PR.PS-06)* |
| **Control Description** | Establish enterprise cryptographic architecture standards that enable cryptographic algorithms, protocols, libraries and key management mechanisms to be replaced or upgraded without extensive application or infrastructure redesign. Use modular cryptographic components, abstraction layers, configurable algorithm selection and centralised cryptographic services where appropriate. Incorporate crypto-agility requirements into architecture reviews, software development standards, procurement and technology lifecycle management. |
| **Inherent Risk** | **High** |
| **Sample Control Artifact** | Architecture standard / design pattern for crypto-agility (abstraction layer, configurable algorithms) and sample code or config demonstrating algorithm swap capability. |

**Framework Mappings**

| Framework | Reference |
|-----------|-----------|
| OSFI | Quantum Readiness Bulletin (Cryptographic agility for timely algorithm upgrades) |
| COBIT | BAI03 (Managed Solutions Identification and Build); APO13 (Managed Security) |
| ISO 27001 | A.8.24 (Use of cryptography); A.8.9 (Configuration management) |
| NIST CSF | PR.PS-06 (Software securely developed and managed – supports agility) |
| Canadian / US / EU | DORA RTS Art. 6 (Update cryptographic technology as cryptanalysis evolves); NIST PQC / US EO |
| PCI-DSS | Req. 3.5 / 4.1 (Cryptographic standards that can be updated; key management) |

---

### 6.2 Accumulated Cryptographic Debt in Legacy Assets

| Field | Detail |
|-------|--------|
| **Risk Description** | Legacy platforms, firmware and hardware (e.g. embedded, medical or industrial equipment, long-lived core systems) with rigid or absent cryptographic protection can cost more to keep running than to modernise. Where PQC isn’t technically feasible, full replacement may be the only option. *(Deloitte GV.OC-04, GV.RR-03, PR.PS-03)* |
| **Control Description** | Establish a cryptographic debt assessment and remediation programme to identify legacy systems, hardware, firmware, applications and embedded devices that cannot readily support PQC. Evaluate upgrade feasibility, vendor support, operational dependencies, business criticality and replacement costs. Define remediation plans that include upgrades, compensating controls, isolation, replacement or retirement, with documented exceptions and risk acceptance for assets that cannot immediately migrate. |
| **Inherent Risk** | **High** |
| **Sample Control Artifact** | Legacy cryptographic debt register with remediation options (upgrade / compensate / replace / accept) and approved exception records. |

**Framework Mappings**

| Framework | Reference |
|-----------|-----------|
| OSFI | B-13 P4 (Technology architecture); P5 (Asset management & technology currency) |
| COBIT | BAI03 (Managed Solutions Identification and Build) |
| ISO 27001 | A.8.9 (Configuration management); A.8.24 (Use of cryptography) |
| NIST CSF | GV.OC-04 (Critical services and functions identified); PR.PS-03 (Configuration management practices) |
| Canadian / US / EU | DORA Art. 8 (Identification and treatment of legacy ICT systems) |
| PCI-DSS | Req. 6.3 / 6.4 (Secure development and change; address vulnerabilities in legacy) |

---

### 6.3 Protection Applied at Too Few Layers

| Field | Detail |
|-------|--------|
| **Risk Description** | Relying only on quantum-resistant network protection (e.g. a PQC-enabled VPN) leaves data, database and application layers exposed, with no defence in depth. *(Deloitte PR.DS, PR.IR)* |
| **Control Description** | Implement a defence-in-depth strategy that applies quantum-resistant cryptographic protection across relevant network, transport, application, database, storage, endpoint and data protection layers. Assess cryptographic exposure across the complete data lifecycle, including data in transit, at rest and in use where applicable. Validate that protection at one layer does not create an assumption that other cryptographic dependencies are adequately secured. |
| **Inherent Risk** | **Medium** |
| **Sample Control Artifact** | Defence-in-depth diagram or control matrix showing quantum-resistant protection at network, transport, application and data layers for a critical system. |

**Framework Mappings**

| Framework | Reference |
|-----------|-----------|
| OSFI | B-13 P15 (Defend – multi-layer preventive controls; strong cryptography) |
| COBIT | DSS05 (Managed Security Services) |
| ISO 27001 | A.8.20–A.8.24 (Network, application, cryptography and related controls) |
| NIST CSF | PR.DS (Data security); PR.IR (Platform security – defence in depth) |
| Canadian / US / EU | DORA Art. 9 (Protection and prevention – multi-layered ICT security); CCCS defence-in-depth |
| PCI-DSS | Req. 3 & 4 (Protect stored data and encrypt transmission – multiple layers) |

---

### 6.4 Poorly Governed Hybrid and Fallback Modes

| Field | Detail |
|-------|--------|
| **Risk Description** | Hybrid key exchange and fallback to classical cryptography support continuity and compatibility. Left unmanaged, they can leave assets exposed or allow downgrades, and may be unsuitable for assets needing high confidentiality or integrity. *(GSMA §3.5, Annex B; Deloitte ID.RA-06)* |
| **Control Description** | Establish technical standards and governance requirements for hybrid classical/PQC cryptographic implementations and fallback mechanisms. Specify approved algorithms, protocol configurations, downgrade protections, negotiation requirements, key handling and deprecation criteria. Test hybrid configurations for interoperability and security, monitor fallback activity and require formal approval, documented justification and time-bound remediation for any continued reliance on quantum-vulnerable algorithms. |
| **Inherent Risk** | **Medium** |
| **Sample Control Artifact** | Technical standard for hybrid/PQC configurations, approved cipher suites, and monitoring report of any fallback/downgrade events. |

**Framework Mappings**

| Framework | Reference |
|-----------|-----------|
| OSFI | Quantum guidance (Govern hybrid classical/PQC and fallback to avoid exposure) |
| COBIT | APO13 (Managed Security) |
| ISO 27001 | A.8.24 (Use of cryptography – approved algorithms, configurations, deprecation) |
| NIST CSF | ID.RA-06 (Risk responses identified and prioritized) |
| Canadian / US / EU | DORA RTS Art. 6 (Algorithm selection and updates); NIST hybrid PQC guidance |
| PCI-DSS | Req. 3.5 / 4.1 (Only approved cryptographic methods; no weak fallbacks) |

---

## 7. Migration Programme and Solution Delivery

### 7.1 Underestimated Migration Lead Time

| Field | Detail |
|-------|--------|
| **Risk Description** | Migration across a complex estate can take many years (GSMA cites industry experience of 5–20 years, depending on size and complexity), plus long design, test and acceptance cycles for products and services. If lead time is underestimated, assets can become vulnerable before they are protected. *(GSMA §3.2.2, §4.1, §4.2.3)* |
| **Control Description** | Develop a phased, risk-based PQC migration roadmap informed by the cryptographic inventory, business dependencies, system criticality, supplier readiness and technical complexity. Include discovery, architecture, procurement, development, testing, deployment and decommissioning activities, with realistic lead times, dependencies and milestones. Review migration assumptions periodically and accelerate remediation for assets with high confidentiality shelf life or critical operational dependencies. |
| **Inherent Risk** | **High** |
| **Sample Control Artifact** | Phased migration roadmap with realistic milestones, dependencies and evidence of periodic timeline re-baselining. |

**Framework Mappings**

| Framework | Reference |
|-----------|-----------|
| OSFI | Quantum Readiness Phases & Timelines (Realistic multi-year phased migration planning) |
| COBIT | BAI01 (Managed Programmes and Projects) |
| ISO 27001 | Clause 6 (Planning); Clause 8 (Operation) |
| NIST CSF | GV / ID functions (Risk-informed planning) |
| Canadian / US / EU | OSFI / CCCS / G7 / NIST recommended multi-year roadmaps |
| PCI-DSS | Req. 6 / 12 (Change and project management for security-impacting migrations) |

---

### 7.2 Inadequate Funding and Resourcing

| Field | Detail |
|-------|--------|
| **Risk Description** | If migration costs, including replacing assets that cannot support PQC, aren’t built into multi-year budgets, the programme stalls midway or defaults to a costlier reactive response. *(Deloitte GV.RR-03, GV.OC-04)* |
| **Control Description** | Establish a multi-year financial and resource plan for quantum readiness and PQC migration. Include funding for cryptographic discovery, specialist personnel, technology upgrades, vendor engagement, testing, hardware replacement, software remediation, operational support and legacy system retirement. Align programme funding to assessed risk and migration priorities and periodically review expenditure, resource capacity and forecast costs against the approved roadmap. |
| **Inherent Risk** | **High** |
| **Sample Control Artifact** | Multi-year budget line / business case for PQC migration with approved funding and resource plan. |

**Framework Mappings**

| Framework | Reference |
|-----------|-----------|
| OSFI | B-13 P1 (Adequate resourcing); P2 (Strategy with measurable goals and funding) |
| COBIT | APO06 (Managed Budget and Costs); APO07 (Managed Human Resources) |
| ISO 27001 | Clause 5.1 (Leadership ensures resources); Clause 7.1 (Resources) |
| NIST CSF | GV.RR-03 (Resources allocated); GV.OC-04 (Critical services identified to prioritise investment) |
| Canadian / US / EU | DORA Art. 5 (Management body ensures resources for ICT risk framework) |
| PCI-DSS | Req. 12.4 (Management assigns responsibility and provides resources) |

---

### 7.3 Uncoordinated Delivery and No Progress Measurement

| Field | Detail |
|-------|--------|
| **Risk Description** | Isolated pilots that aren’t aligned to initiatives such as Zero Trust or cloud migration, and the absence of maturity measures, leave management unable to track progress or evidence readiness to boards and regulators. *(Deloitte GV.RM-07, GV.OV, CSF Tiers)* |
| **Control Description** | Establish a centrally coordinated PQC migration programme with defined workstreams, accountable owners, milestones, dependencies and governance oversight. Integrate migration activities with relevant enterprise initiatives, including Zero Trust, cloud transformation, infrastructure modernisation and technology refresh programmes. Define measurable key performance indicators and maturity assessments covering inventory completeness, risk remediation, migration progress, supplier readiness, crypto-agility and outstanding residual exposure. |
| **Inherent Risk** | **Medium** |
| **Sample Control Artifact** | Programme status report / dashboard showing KPIs (inventory coverage, systems migrated, residual exposure) reported to steering committee. |

**Framework Mappings**

| Framework | Reference |
|-----------|-----------|
| OSFI | B-13 P2, P3, P6 (Strategy, risk framework, project management with measurable outcomes) |
| COBIT | BAI01 (Managed Programmes and Projects); MEA01 (Monitored, Evaluated and Assessed Performance) |
| ISO 27001 | Clause 6.2 (Information security objectives); Clause 9 (Performance evaluation) |
| NIST CSF | GV.RM-07 (Risk management processes reviewed for effectiveness); GV.OV (Outcomes used to inform decisions) |
| Canadian / US / EU | DORA Art. 6 (Framework reviewed at least annually; measurable resilience objectives) |
| PCI-DSS | Req. 12.1 / 12.4 (Policy and program with assigned responsibility and review) |

---

### 7.4 Immature or Flawed PQC Implementation

| Field | Detail |
|-------|--------|
| **Risk Description** | PQC standards and protocol integrations are still maturing, so adopting too early or without a selection policy can lock in choices that later need rework. New code, messages and processing can also introduce implementation flaws and side-channel weaknesses, potentially raising exposure to classical attacks while lowering quantum exposure. *(GSMA Annex B; Deloitte GV.RM-04)* |
| **Control Description** | Establish a cryptographic technology selection and approval process based on recognised standards, approved algorithms, security guidance and relevant implementation maturity. Require security architecture reviews, secure development practices, code review, cryptographic implementation validation and independent security testing. Monitor changes to PQC standards and known vulnerabilities, and maintain processes to update or replace implementations when weaknesses or superseding standards emerge. |
| **Inherent Risk** | **High** |
| **Sample Control Artifact** | Security architecture review and independent cryptographic implementation test / code review report for a PQC pilot. |

**Framework Mappings**

| Framework | Reference |
|-----------|-----------|
| OSFI | Quantum Bulletin (Follow recognised standards; validate implementations) |
| COBIT | BAI03 (Managed Solutions Identification and Build); APO13 (Managed Security) |
| ISO 27001 | A.8.24 (Use of cryptography); A.8.25–A.8.27 (Secure development, application security, coding principles) |
| NIST CSF | GV.RM-04 (Risk management outcomes inform technology decisions) |
| Canadian / US / EU | NIST PQC standards (FIPS 203/204/205); DORA RTS Art. 6 (Cryptographic controls based on risk) |
| PCI-DSS | Req. 6.2 / 6.3 (Secure development processes; protect custom code) |

---

### 7.5 Insufficient Interoperability and Performance Testing

| Field | Detail |
|-------|--------|
| **Risk Description** | Untested PQC changes can break connections with partners, suppliers and legacy systems or degrade performance, especially without representative test environments or independent validation. *(GSMA §4.2.3, §5.2.3.3; Deloitte GV.SC-02, PR.IR)* |
| **Control Description** | Establish a formal PQC testing framework covering functional correctness, interoperability, protocol compatibility, security, performance, scalability and operational resilience. Test implementations against representative production environments, legacy platforms, network infrastructure, external partners and supplier systems. Evaluate increased key and signature sizes, message overhead, latency, throughput and resource consumption. Require documented test results and formal security and operational approval before production deployment. |
| **Inherent Risk** | **Medium** |
| **Sample Control Artifact** | Interoperability and performance test report (latency, throughput, message size) against representative production-like environment with sign-off. |

**Framework Mappings**

| Framework | Reference |
|-----------|-----------|
| OSFI | B-13 P6 / P7 (Project & SDLC governance; testing); P13 (Recovery testing) |
| COBIT | BAI03 (Managed Solutions Identification and Build); BAI07 (Managed Change Acceptance and Transitioning) |
| ISO 27001 | A.8.29 (Security testing in development and acceptance); A.8.32 (Change management) |
| NIST CSF | GV.SC-02 (Roles with suppliers for secure interoperation); PR.IR (Platform resilience) |
| Canadian / US / EU | DORA Art. 24–26 (Digital operational resilience testing, including advanced testing) |
| PCI-DSS | Req. 6.2.4 / 11.3 (Security testing of applications and systems before deployment) |

---

### 7.6 Business Disruption from Cryptographic Migration

| Field | Detail |
|-------|--------|
| **Risk Description** | Changing cryptography can break dependent business processes, data flows and third-party connections (e.g. payments, claims processing, patient or customer services), causing outages or failed transactions if not planned with business owners. *(Deloitte GV.OC-04, GV.RM-04)* |
| **Control Description** | Implement controlled migration and deployment procedures that include business impact assessments, dependency mapping, stakeholder engagement, phased rollouts, pilot deployments, rollback arrangements and contingency plans. Coordinate changes with application owners, operations teams, suppliers and business stakeholders. Validate critical business processes and service availability before and after migration, and ensure that migration windows and recovery arrangements align with operational requirements. |
| **Inherent Risk** | **Medium** |
| **Sample Control Artifact** | Business impact assessment, pilot results, rollback plan and post-migration service availability confirmation for a critical system. |

**Framework Mappings**

| Framework | Reference |
|-----------|-----------|
| OSFI | B-13 P6 (Project management); P12–P13 (Disaster recovery and scenario testing) |
| COBIT | DSS04 (Managed Continuity); BAI07 (Managed Change Acceptance and Transitioning) |
| ISO 27001 | A.5.29 (Information security during disruption); A.5.30 (ICT readiness for business continuity) |
| NIST CSF | GV.OC-04 (Critical services identified); GV.RM-04 (Outcomes inform decisions) |
| Canadian / US / EU | DORA Art. 11 (Response and recovery plans; business continuity); OSFI E-21 |
| PCI-DSS | Req. 12.10 (Incident response plan that minimises business impact) |

---

## 8. Key Management, PKI and Identity

### 8.1 Compromise of Trust Infrastructure (PKI, Certificates and Key Exchange)

| Field | Detail |
|-------|--------|
| **Risk Description** | Once a CRQC exists, attackers could break or forge certificates, signatures and key exchanges (PKI, TLS, VPN/IPsec). That would let them impersonate users, devices and services, intercept traffic or forge signed software and firmware updates. Compromise of central identity or management infrastructure could give control of many systems at once. *(GSMA §3.2.2, §4.2.3, §5.2.3.2; Deloitte ID.RA-09)* |
| **Control Description** | Establish a PQC migration and resilience programme for public key infrastructure, certificate authorities, digital signatures, key exchange protocols and associated trust services. Prioritise critical trust infrastructure, including root and intermediate certificate authorities, identity services, TLS, VPN/IPsec and software-signing infrastructure. Implement approved quantum-resistant algorithms and protocols as appropriate, strengthen key protection and certificate lifecycle controls, and validate trust-chain interoperability and recovery procedures. |
| **Inherent Risk** | **High** |
| **Sample Control Artifact** | PKI / certificate authority migration plan, root/intermediate CA inventory, and test results for quantum-resistant certificate issuance and validation. |

**Framework Mappings**

| Framework | Reference |
|-----------|-----------|
| OSFI | B-13 3.2.2 (Strong cryptographic technologies & key protection); P15 (Defend critical trust infrastructure) |
| COBIT | DSS05 (Managed Security Services) |
| ISO 27001 | A.8.24 (Use of cryptography); A.5.17 (Authentication information) |
| NIST CSF | ID.RA-09 (Vulnerability of critical services assessed); PR.AA (Identity and access control) |
| Canadian / US / EU | DORA RTS Art. 6–7 (Encryption policy & full cryptographic key management lifecycle); NIST / CCCS PKI & PQC |
| PCI-DSS | Req. 3.5–3.7 (Cryptographic key management); 4.1 (Strong cryptography for transmission); 8 (Authentication) |

---

### 8.2 Quantum-Vulnerable Authenticators and Credentials

| Field | Detail |
|-------|--------|
| **Risk Description** | Credentials and authentication mechanisms for users, services and hardware that rely on vulnerable cryptography could be spoofed, giving unauthorised access to systems and data. *(GSMA §5.2.3.2; Deloitte PR.AA)* |
| **Control Description** | Identify and assess authentication mechanisms, digital certificates, credentials and device identities that depend on quantum-vulnerable cryptography. Develop a migration plan for affected authentication and authorisation systems, incorporating approved PQC mechanisms and appropriate quantum-resistant credential protection. Validate user, service and device authentication, maintain secure credential issuance and revocation processes, and monitor for unauthorised access and authentication anomalies. |
| **Inherent Risk** | **High** |
| **Sample Control Artifact** | Inventory of authentication mechanisms relying on vulnerable crypto + migration plan and sample quantum-resistant credential issuance record. |

**Framework Mappings**

| Framework | Reference |
|-----------|-----------|
| OSFI | B-13 3.2.7 (Identity & access management; strong authentication; privileged access) |
| COBIT | DSS05 (Managed Security Services – access privileges) |
| ISO 27001 | A.5.15–A.5.18 (Access control, identity management, authentication, access rights); A.8.24 (Cryptography for authenticators) |
| NIST CSF | PR.AA (Identity management, authentication and access control) |
| Canadian / US / EU | DORA Art. 9(4) (Strong authentication mechanisms & protection of cryptographic keys); PIPEDA / GDPR |
| PCI-DSS | Req. 8 (Identify and authenticate access to system components) |

---

### 8.3 Weak Key and Certificate Lifecycle Management

| Field | Detail |
|-------|--------|
| **Risk Description** | Manual or fragmented handling of keys, certificates and pre-shared keys, including secure out-of-band distribution, increases errors, expiry outages and key compromise as cryptographic complexity grows. *(GSMA Annex B; Deloitte PR.PS-01)* |
| **Control Description** | Establish standardised, centralised key and certificate lifecycle management processes covering generation, distribution, storage, rotation, renewal, revocation, archival and destruction. Apply cryptographic key protection, access restrictions, segregation of duties, secure backup and recovery, certificate expiry monitoring and auditable key handling procedures. Review lifecycle processes to accommodate PQC algorithm requirements, larger key and signature sizes and changes to cryptographic protocols. |
| **Inherent Risk** | **High** |
| **Sample Control Artifact** | Key & certificate lifecycle procedure, central inventory/expiry dashboard screenshot, and sample rotation / revocation evidence. |

**Framework Mappings**

| Framework | Reference |
|-----------|-----------|
| OSFI | B-13 3.2.2 (Controls for protection of encryption keys throughout lifecycle) |
| COBIT | DSS05 (Managed Security Services) |
| ISO 27001 | A.8.24 (Use of cryptography – including key management) |
| NIST CSF | PR.PS-01 (Configuration management practices protect software and systems) |
| Canadian / US / EU | DORA RTS Art. 7 (Full key lifecycle; certificate register); NIST SP 800-57 |
| PCI-DSS | Req. 3.5–3.7 (Documented cryptographic key management procedures and secure storage) |

---

### 8.4 Key Custody in Hardware that Can’t Be Upgraded

| Field | Detail |
|-------|--------|
| **Risk Description** | HSMs, key management systems and other hardware that stores or protects keys may rely on quantum-vulnerable algorithms or be unable to support PQC. The organisation’s most sensitive keys then have no practical upgrade path, and replacement can be slow and costly. *(GSMA §3.2.4; Deloitte ID.AM-01, GV.SC-04, PR.PS-03)* |
| **Control Description** | Maintain an inventory and capability assessment of hardware security modules (HSMs), key management systems, trusted platform modules and other hardware responsible for cryptographic key custody. Require suppliers to disclose PQC support, firmware upgrade capabilities, cryptographic algorithm roadmaps and product lifecycle commitments. Establish migration, upgrade or replacement plans for hardware that cannot support approved quantum-resistant algorithms, ensuring that secure key generation, storage, backup and recovery remain available throughout the transition. |
| **Inherent Risk** | **High** |
| **Sample Control Artifact** | HSM / key management system capability assessment and approved upgrade or replacement roadmap with interim compensating controls. |

**Framework Mappings**

| Framework | Reference |
|-----------|-----------|
| OSFI | B-13 P5 (Asset inventory & technology currency); 3.2.2 (Cryptographic key protection; HSM/vendor capabilities) |
| COBIT | BAI09 (Managed Assets); APO10 (Managed Vendors) |
| ISO 27001 | A.8.24 (Use of cryptography); A.5.19 (Supplier relationships) |
| NIST CSF | ID.AM-01 (Assets inventoried); PR.PS-03 (Configuration management); GV.SC-04 (Supplier prioritisation) |
| Canadian / US / EU | DORA Art. 8 (Legacy ICT systems identified and treated); RTS Art. 7 (Key management including hardware) |
| PCI-DSS | Req. 3.5 / 3.6 (Secure cryptographic key storage – HSMs preferred; key management) |

---

## 9. Security Monitoring and Incident Response

### 9.1 Limited Indicators of Quantum-Enabled Compromise

| Field | Detail |
|-------|--------|
| **Risk Description** | Compromise by a CRQC may leave few detectable indicators, so exposure can go unnoticed without quantum-specific threat intelligence and active monitoring of cryptographic posture. *(Deloitte ID.RA-02)* |
| **Control Description** | Establish threat intelligence and security monitoring processes that consider quantum-related cryptographic threats, including potential CRQC-enabled attacks, compromised public-key algorithms, forged signatures and harvested encrypted data. Monitor relevant threat intelligence, cryptographic vulnerability disclosures, standards updates and indicators of compromise affecting cryptographic infrastructure. Define procedures for escalating emerging quantum threats and reassessing exposed assets and associated risk. |
| **Inherent Risk** | **Medium** |
| **Sample Control Artifact** | Threat intelligence feed configuration and sample alert / hunt report focused on cryptographic compromise indicators. |

**Framework Mappings**

| Framework | Reference |
|-----------|-----------|
| OSFI | B-13 P14 (Identify threats & vulnerabilities); P16 (Detect – continuous monitoring & threat intelligence) |
| COBIT | DSS05 (Managed Security Services – security monitoring) |
| ISO 27001 | A.5.7 (Threat intelligence); A.8.16 (Monitoring activities) |
| NIST CSF | ID.RA-02 (Cyber threat intelligence received); DE.CM (Continuous monitoring) |
| Canadian / US / EU | DORA Art. 10 (Detection of anomalous activities); Art. 17 (ICT-related incident management); CCCS threat intel |
| PCI-DSS | Req. 10 (Log and monitor access); Req. 11 (Regular testing) |

---

### 9.2 No Continuous Cryptographic Monitoring

| Field | Detail |
|-------|--------|
| **Risk Description** | Monitoring that doesn’t span all layers and third-party systems lets deprecated algorithms, unauthorised cryptography and unlogged changes to cryptographic assets go unseen. *(Deloitte DE.CM, PR.PS-04, PR.PS-05)* |
| **Control Description** | Implement continuous or scheduled monitoring of cryptographic assets, configurations, algorithms, protocols, certificates and key management services across enterprise and third-party environments. Detect the use of deprecated or unauthorised algorithms, configuration drift, unauthorised cryptographic changes, certificate anomalies and deviations from approved cryptographic standards. Integrate monitoring with security operations, vulnerability management and configuration management processes. |
| **Inherent Risk** | **Medium** |
| **Sample Control Artifact** | SIEM / continuous monitoring dashboard or report showing detection of deprecated algorithms, certificate anomalies or unauthorised crypto changes. |

**Framework Mappings**

| Framework | Reference |
|-----------|-----------|
| OSFI | B-13 P16 (Continuous, centralised logging and detection) |
| COBIT | DSS05 (Managed Security Services – perform security monitoring) |
| ISO 27001 | A.8.15 (Logging); A.8.16 (Monitoring activities) |
| NIST CSF | DE.CM (Continuous monitoring); PR.PS-04 / PR.PS-05 (Logs and monitoring of software and systems) |
| Canadian / US / EU | DORA Art. 10 (Mechanisms to detect anomalous activities and ICT incidents); OSFI logging expectations |
| PCI-DSS | Req. 10 (Implement log management to reconstruct events; protect and review logs) |

---

### 9.3 Hybrid Attack Chains Assessed in Isolation

| Field | Detail |
|-------|--------|
| **Risk Description** | A quantum-enabled exploit combined with classical weaknesses (e.g. a forged software signature leading an administrator to install malware) may be missed if each risk is assessed separately. *(GSMA §3.2.3)* |
| **Control Description** | Incorporate quantum-enabled attack scenarios into threat modelling, attack-path analysis and enterprise security assessments. Evaluate how quantum-enabled compromise of cryptographic controls could combine with conventional vulnerabilities, identity compromise, software supply chain attacks and privilege escalation. Assess the resulting impact across interconnected systems and business processes and implement layered preventive, detective and response controls to address complete attack scenarios. |
| **Inherent Risk** | **Medium** |
| **Sample Control Artifact** | Threat model or attack-path analysis document that explicitly combines quantum-enabled and classical attack steps for a critical service. |

**Framework Mappings**

| Framework | Reference |
|-----------|-----------|
| OSFI | B-13 P14 (Threat modelling, intelligence-led testing and assessment of attack paths) |
| COBIT | APO12 (Managed Risk) |
| ISO 27001 | A.5.7 (Threat intelligence); A.8.8 (Management of technical vulnerabilities) |
| NIST CSF | ID.RA (Threat modelling practices across functions) |
| Canadian / US / EU | DORA Art. 8–9 (Holistic identification of ICT risk and interdependencies); CCCS / NIST attack-path guidance |
| PCI-DSS | Req. 6.3 / 11.3 (Vulnerability assessment and penetration testing considering chained attacks) |

---

### 9.4 Incident Response not Prepared for Cryptographic Compromise

| Field | Detail |
|-------|--------|
| **Risk Description** | Incident response plans, playbooks and exercises that don’t cover CRQC-based compromise or failed migrations, or that leave out suppliers running cryptographic services, make the organisation slow to detect, escalate and contain a cryptographic incident. *(Deloitte GV.SC-07, GV.SC-08)* |
| **Control Description** | Update cybersecurity incident response plans and playbooks to include quantum-related cryptographic compromise, certificate and key compromise, compromised digital signatures, failed PQC migration and supplier-related cryptographic incidents. Define detection, triage, escalation, containment, revocation, key rotation, recovery and stakeholder notification procedures. Conduct tabletop exercises and technical simulations involving security operations, PKI teams, business owners and relevant third-party providers. |
| **Inherent Risk** | **High** |
| **Sample Control Artifact** | Updated incident response playbook covering cryptographic compromise / failed migration scenarios + tabletop exercise report and attendance. |

**Framework Mappings**

| Framework | Reference |
|-----------|-----------|
| OSFI | B-13 P17 (Respond and recover; incident management covering third parties); Incident Reporting Advisory |
| COBIT | DSS02 (Managed Service Requests and Incidents); DSS04 (Managed Continuity) |
| ISO 27001 | A.5.24–A.5.28 (Information security incident management) |
| NIST CSF | GV.SC-07 / GV.SC-08 (Response and recovery planning includes suppliers); RS.* (Respond function) |
| Canadian / US / EU | DORA Art. 17–19 (ICT-related incident management process, classification and reporting); OSFI incident reporting |
| PCI-DSS | Req. 12.10 (Implement and maintain an incident response plan; test annually) |

---

### 9.5 No Plan for Exposure of Harvested Data

| Field | Detail |
|-------|--------|
| **Risk Description** | If sensitive data has already been harvested, the absence of a response and recovery strategy for its eventual exposure leaves the organisation unprepared for legal, regulatory, customer and reputational consequences. *(GSMA §5.5, §3.4)* |
| **Control Description** | Establish a response and recovery strategy for sensitive information that may have been intercepted, exfiltrated or retained in encrypted form by threat actors for future decryption. Identify affected datasets, assess confidentiality shelf life and potential future exposure, and define legal, regulatory, contractual and customer notification procedures. Maintain documented decision-making, communications, remediation and recovery arrangements, recognising that previously harvested data cannot be retrospectively protected through subsequent cryptographic migration. |
| **Inherent Risk** | **High** |
| **Sample Control Artifact** | Documented HNDL exposure response plan (notification, legal, customer, remediation) with decision log and owners. |

**Framework Mappings**

| Framework | Reference |
|-----------|-----------|
| OSFI | Quantum Bulletin (Address HNDL exposure in response and recovery planning) |
| COBIT | DSS02 (Managed Service Requests and Incidents) |
| ISO 27001 | A.5.26 (Response to information security incidents); A.5.34 (Privacy and protection of PII) |
| NIST CSF | RS / RC functions (Data exposure scenarios) |
| Canadian / US / EU | PIPEDA / GDPR (Breach notification and response); DORA Art. 17–19; CCCS HNDL guidance |
| PCI-DSS | Req. 12.10 (Incident response plan addresses data compromise scenarios) |

---

## 10. IT Operations, Change and Resilience

### 10.1 Cryptographic Impact Missing from Change Control

| Field | Detail |
|-------|--------|
| **Risk Description** | New systems, upgrades and procurements approved without considering their cryptography add vulnerable algorithms and deepen cryptographic debt. *(Deloitte ID.RA-07, GV.PO-02)* |
| **Control Description** | Incorporate mandatory cryptographic impact assessments into IT change management, solution architecture reviews, software development and technology procurement processes. Require changes to identify cryptographic algorithms, protocols, certificates, key management dependencies and PQC compatibility. Ensure that new systems and upgrades comply with approved cryptographic standards, crypto-agility requirements and the organisation's quantum readiness roadmap before approval and deployment. |
| **Inherent Risk** | **Medium** |
| **Sample Control Artifact** | Change request form / CAB checklist requiring cryptographic impact assessment, with sample completed change record. |

**Framework Mappings**

| Framework | Reference |
|-----------|-----------|
| OSFI | B-13 P8 (Change and release management – controlled changes with security consideration) |
| COBIT | BAI06 (Managed Changes) |
| ISO 27001 | A.8.32 (Change management) |
| NIST CSF | ID.RA-07 (Changes assessed for cybersecurity impact); GV.PO-02 (Policy reviewed when changes occur) |
| Canadian / US / EU | DORA Art. 9 / RTS Art. 8–9 (ICT operations and change procedures address security) |
| PCI-DSS | Req. 6.4 / 6.5 (Change control processes for security-impacting changes) |

---

### 10.2 Regression to Vulnerable Cryptography

| Field | Detail |
|-------|--------|
| **Risk Description** | Patches, configuration changes or fallback behaviour can quietly revert migrated assets to quantum-vulnerable algorithms, undoing earlier progress. *(Deloitte ID.RA-06, ID.RA-07)* |
| **Control Description** | Establish cryptographic configuration management and continuous compliance controls to prevent systems from reverting to deprecated or quantum-vulnerable algorithms. Maintain approved cryptographic baselines, automated configuration validation, secure deployment pipelines and version-controlled cryptographic configurations. Monitor changes, patches and fallback behaviour for deviations and require investigation, remediation and formal exception approval where compliance cannot be maintained. |
| **Inherent Risk** | **Medium** |
| **Sample Control Artifact** | Configuration baseline and automated compliance scan report showing no regression to quantum-vulnerable algorithms after change/patch. |

**Framework Mappings**

| Framework | Reference |
|-----------|-----------|
| OSFI | B-13 P8 (Change management prevents uncontrolled reversion; configuration baselines) |
| COBIT | BAI06 (Managed Changes); DSS05 (Managed Security Services) |
| ISO 27001 | A.8.9 (Configuration management); A.8.24 (Use of cryptography – approved algorithms only) |
| NIST CSF | ID.RA-06 / ID.RA-07 (Risk responses and change impact assessment) |
| Canadian / US / EU | DORA RTS Art. 6 (Maintain and update cryptographic controls; prevent weak configurations) |
| PCI-DSS | Req. 2.2 / 6.4 (Configuration standards and change control to prevent insecure states) |

---

### 10.3 Performance and Capacity Degradation

| Field | Detail |
|-------|--------|
| **Risk Description** | PQC changes message sizes, message sequences and processing load. On constrained devices (e.g. IoT, smart cards, medical or industrial equipment) and high-volume systems (e.g. payment, trading, messaging or network infrastructure), this can degrade latency, capacity or availability. *(GSMA Annex B; Deloitte PR.IR, GV.RM-04)* |
| **Control Description** | Conduct performance, capacity and resource assessments before deploying PQC algorithms and protocols into production environments. Evaluate computational overhead, memory consumption, bandwidth requirements, message sizes, latency, throughput and processing capacity across relevant devices, applications and network infrastructure. Establish performance acceptance criteria, conduct representative load and stress testing, and implement capacity upgrades or architectural adjustments where necessary. |
| **Inherent Risk** | **Medium** |
| **Sample Control Artifact** | Pre-production performance/capacity test results for PQC algorithms with acceptance criteria and capacity upgrade evidence where required. |

**Framework Mappings**

| Framework | Reference |
|-----------|-----------|
| OSFI | B-13 P4 (Technology architecture; capacity and performance considerations) |
| COBIT | BAI04 (Managed Availability and Capacity) |
| ISO 27001 | A.8.6 (Capacity management); A.8.13 (Information backup – performance implications) |
| NIST CSF | PR.IR (Platform security includes performance and capacity aspects of resilience); GV.RM-04 |
| Canadian / US / EU | DORA Art. 9 / RTS Art. 9 (Capacity and performance management of ICT systems) |
| PCI-DSS | Req. 6 / 12 (Changes including cryptographic assessed for operational impact) |

---

### 10.4 Continuity and Recovery Plans Exclude Cryptographic Failure

| Field | Detail |
|-------|--------|
| **Risk Description** | Business continuity and disaster recovery plans that don’t consider a CRQC-driven loss of availability or integrity, or a failed cryptographic migration, can prolong outages of critical services. Suppliers responsible for cryptographic services may also be missing from recovery arrangements. *(Deloitte GV.SC-09, ID.RA-04, ID.RA-06; GSMA §4.2.3)* |
| **Control Description** | Incorporate cryptographic compromise, PQC migration failure, key management disruption, certificate infrastructure outages and loss of cryptographic service availability into business continuity and disaster recovery plans. Define recovery objectives, secure backup and restoration procedures, alternative trust and key management arrangements, rollback capabilities and supplier recovery responsibilities. Conduct periodic exercises to validate the ability to restore critical services while maintaining appropriate cryptographic security. |
| **Inherent Risk** | **High** |
| **Sample Control Artifact** | BCP/DR plan section covering cryptographic failure or migration rollback, plus latest exercise results demonstrating recovery of critical services. |

**Framework Mappings**

| Framework | Reference |
|-----------|-----------|
| OSFI | B-13 P12–P13 (Disaster recovery programme and scenario testing including technology failure) |
| COBIT | DSS04 (Managed Continuity) |
| ISO 27001 | A.5.29 (Information security during disruption); A.5.30 (ICT readiness for business continuity); A.8.13 (Information backup) |
| NIST CSF | GV.SC-09 (Supply chain risk management plan includes recovery); ID.RA-04 / ID.RA-06 (Business impact and risk response) |
| Canadian / US / EU | DORA Art. 11–12 (Response and recovery plans; backup and restore; testing); OSFI E-21 |
| PCI-DSS | Req. 12.10 (Incident response and recovery planning; test the plan) |

---

## Source Key

Bracketed references at the end of each risk description point to the source material:

- **GSMA** – [Guidelines for Quantum Risk Management for Telco, v1.0](https://www.gsma.com/get-involved/working-groups/wp-content/uploads/2023/09/Guidelines-for-Quantum-Risk-Management-for-Telco-v1.0.pdf). Section numbers (for example §3.2.1) refer to this document.
- **Deloitte** – [Cryptographic Resilience Community Profile](https://www.deloitte.com/content/dam/assets-shared/docs/services/consulting/2026/deloitte-cryptographic-resilience-community.pdf). Identifiers such as GV.RM-03 are NIST CSF 2.0 subcategories.

---

*Document generated for improved readability and navigation on GitHub.*
