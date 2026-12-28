> **Unofficial. Not MOD or NCSC endorsed.** All examples are notional. Any resemblance to a real programme would be deeply alarming.

# Appendix A: The evidence test set

This is the book's single version of the truth. Each row is one test: a thing you can show, or can't. The tests hang on the seven MOD steps, because that's the order you'll meet them in. Each is indexed to NIST CSF 2.0, with CSF 1.1 alongside for anyone still on the older version, and the Def Stan 05-138 controls that cover the same ground.

There are 67 tests. That's deliberate. A test set you can read in one sitting gets used. A 4,000-row spreadsheet gets filled in.

**Download:** [evidence-tests.csv](../files/evidence-tests.csv) (opens in Excel), or [everything in one zip](../files/sbd-minus-smoke-and-mirrors-files.zip). More on what's what in [Get the files](../get-the-files.md).

## How to use it

- **Delivery teams:** work down your current step. Each test names the artefact that answers it, so you produce one thing that satisfies several questions.
- **Scoring CAAT:** find the CSF outcome you're scoring, find the tests indexed to it, and apply the Chapter 8 rubric. A test you can't evidence scores 1 at most.
- **Suppliers:** the 05-138 column shows which of your controls cover the same ground. Point your customer at that evidence rather than writing it again.

MOD's public guidance says the in-service CAAT question set has 108 questions based on CSF. CSF 1.1 has exactly 108 outcomes, so the 1.1 column very likely lines up with today's CAAT questions. That's an inference from the numbers, not something MOD has said, so check it against your own CAAT record. [The Introduction explains](00-introduction.md#why-csf-20-when-caat-looks-like-11) why the book uses 2.0 anyway.

## How it's built

The tests live in one plain list, `data/evidence-tests.csv`, which opens in Excel or any text editor. That list is the master copy. This page is just a tidier view of it, produced by a short script.

You don't need to run anything to use these tests. If you want to adapt them, edit the list in Excel and use that. Rebuilding this page is optional, needs nothing more than Python 3, and is explained in the book's README. If you do rebuild it, make your changes in the list rather than on this page, because the page is rewritten from the list each time.

The CSF 1.1 column is the nearest equivalent, not an exact match: some 2.0 outcomes are new and have no 1.1 equivalent, shown as a dash. The 05-138 column is worked out, not hand-picked: it lists every 05-138 control that MOD's published Issue 4 mapping links to the same CSF 2.0 outcome. Controls in brackets are ones MOD marks as a partial mapping. Remember MOD's own caveat: 05-138 is written for the whole supplier organisation, so a mapped control may not cover a single capability on its own, and the reverse is true too.

## Step 1: Context

| ID | Test | Source artefact | Good enough | CSF 2.0 | CSF 1.1 | Def Stan 05-138 |
|---|---|---|---|---|---|---|
| T1.01 | A written context statement covers purpose, boundary, data, people, suppliers and interdependencies | Context statement | One page or so; a stranger can draw the boundary from it | GV.OC-01<br>GV.OC-04<br>GV.OC-05 | ID.BE-02<br>ID.BE-03<br>ID.BE-04<br>ID.BE-05 | 1202, 2400 |
| T1.02 | Legal, regulatory and contractual security obligations are listed, including data protection | Context statement | A list with the source of each obligation | GV.OC-03 | ID.GV-03 | 2314, 2316 |
| T1.03 | The SRO is named and has accepted accountability for cyber risk in writing | Context statement, SRO appointment letter | A dated, signed line, not an org chart box | GV.RR-01 | - | 1101, 1103, 2601 |
| T1.04 | A risk appetite statement, per type of harm, is signed by the SRO | Risk appetite statement | Plain words per harm type, used later to score risks | GV.RM-02 | ID.RM-02<br>ID.RM-03 | None mapped |
| T1.05 | The capability is registered and its CAAT record is open | Registration record | Registration reference and date | GV.RM-03 | ID.GV-04 | None mapped |
| T1.06 | Cloud services in the boundary are identified, with the service model of each | Context statement | Each service named as IaaS, PaaS or SaaS with the provider | ID.AM-04 | ID.AM-04 | 1300, 1301 |
| T1.07 | The data the capability will hold is listed, with its highest classification and any personal data | Context statement, data inventory | Data types, classification, personal data yes or no, rough volume | ID.AM-07 | - | 1300, 1301, 2301 |

## Step 2: Plan

| ID | Test | Source artefact | Good enough | CSF 2.0 | CSF 1.1 | Def Stan 05-138 |
|---|---|---|---|---|---|---|
| T2.01 | A Security Management Plan is approved, naming roles, risk method, control index and review triggers | SMP | Short, approved, and referred to by later artefacts | GV.PO-01<br>GV.RR-02 | ID.GV-01<br>ID.AM-06 | 1100, 1102, 2100, 2101, 4100, 4101, 4104 |
| T2.02 | Security roles are named, including the DTSL, with time allocated to them | SMP | Names and percentage of time, not just role titles | GV.RR-02<br>GV.RR-03 | ID.AM-06<br>ID.GV-02 | 1102, 3106, 4104 |
| T2.03 | The risk method is defined: likelihood and impact scales with written definitions tied to the appetite | SMP | Five-point scales with a sentence per point | GV.RM-06 | - | None mapped |
| T2.04 | The budget covers security through life: testing, ITHC, monitoring, retest and disposal | SMP, cost model | A cost line per item, including in-service years | GV.RR-03 | - | 3106, 4104 |
| T2.05 | Training needs for security roles are analysed and planned | Training needs analysis | Who needs what, by when | PR.AT-02 | PR.AT-02<br>PR.AT-03<br>PR.AT-04<br>PR.AT-05 | 2600, 2602, 2603, 2605, 3106 |
| T2.06 | A threat assessment exists, with its source and date | Threat assessment | Named threat sources, their intent and capability, dated | ID.RA-02<br>ID.RA-03 | ID.RA-02<br>ID.RA-03 | 1200, 1201, 1204 |
| T2.07 | Security testing is planned from the start, including the ITHC slot and retest time | SMP, test plan | Test types, timing and provider named; ITHC slot requested | ID.IM-02 | PR.IP-10 | 2403, 2503, 2505, 4103, 4105 |

## Step 3: Risk management

| ID | Test | Source artefact | Good enough | CSF 2.0 | CSF 1.1 | Def Stan 05-138 |
|---|---|---|---|---|---|---|
| T3.01 | Data and components are categorised by confidentiality, integrity and availability impact | Asset categorisation | A rating per asset, with a reason | ID.AM-05 | ID.AM-05 | 2400 |
| T3.02 | A threat model of the design shows attack routes against the assets that matter | Threat model | A diagram with trust boundaries and the routes an attacker would take | ID.RA-03 | ID.RA-03 | 1200, 1201 |
| T3.03 | Each risk is written as cause, event and consequence, with a named owner | Risk register | A sentence a non-specialist can read, not a missing control | ID.RA-05 | ID.RA-05 | 1200, 1201, 2402 |
| T3.04 | Each risk is scored for likelihood and impact, before and after treatment, on the defined scales | Risk register | Inherent and residual scores, both justified in a line | ID.RA-04<br>ID.RA-05 | ID.RA-04<br>ID.RA-05 | 1200, 1201, 2402 |
| T3.05 | Each risk has a treatment decision traced to the controls that deliver it | Risk register, control set | Control IDs against each treated risk | ID.RA-06 | ID.RA-06 | 1200, 1201 |
| T3.06 | Risks outside appetite are escalated to the SRO and decided, with a date | Risk register, SRO decision record | One-page decision per risk, dated, with expiry for acceptances | ID.RA-06<br>GV.RR-01 | ID.RA-06 | 1101, 1103, 1200, 1201, 2601 |
| T3.07 | A DPIA is completed where personal data is processed | DPIA | Completed and signed off by the data protection lead | GV.OC-03 | ID.GV-03 | 2314, 2316 |
| T3.08 | Risks that land on other capabilities are communicated to their owners | Risk register | A record of who was told, and when | GV.RM-05 | - | None mapped |

## Step 4: Define security controls

| ID | Test | Source artefact | Good enough | CSF 2.0 | CSF 1.1 | Def Stan 05-138 |
|---|---|---|---|---|---|---|
| T4.01 | Each control has a statement, owner, risks addressed, inherited or own, and planned evidence | Control set | One row per control; no control without a risk or requirement; each tailoring decision recorded in a line | ID.RA-06<br>GV.RR-02 | ID.RA-06 | 1102, 1200, 1201, 4104 |
| T4.02 | Inherited controls are identified, with their source and how their evidence will be obtained | Control set | Source named (enterprise, provider or supplier) with an evidence route | GV.OC-05<br>GV.SC-07 | ID.BE-01<br>ID.SC-02<br>ID.SC-04 | 1202, 1400 |
| T4.03 | Users, services and devices are authenticated, with access limited to what each needs | Control set, security architecture | Design shows authentication and least privilege for each kind of identity | PR.AA-01<br>PR.AA-03<br>PR.AA-05 | PR.AC-01<br>PR.AC-03<br>PR.AC-04<br>PR.AC-07 | 2200, 2202, 2203, 2205, 2206, 2207, 2208, 2209, 2216, 2217, 2218, 2422, 2702, (2304) |
| T4.04 | Data is protected in transit and at rest in line with its categorisation | Control set, security architecture | Protection stated per data flow and store | PR.DS-01<br>PR.DS-02 | PR.DS-01<br>PR.DS-02 | 2300, 2302, 2308, 2309, 2317, 2318, (2304), (2305), (2310), (2506) |
| T4.05 | A secure configuration baseline is defined for each component type | Configuration baseline | Baseline named and versioned, with deviations recorded | PR.PS-01 | PR.IP-01<br>PR.IP-03 | 2204, 2400, 2401, 2408, 2416, 2418 |
| T4.06 | Networks and environments are segmented to limit an attacker's movement | Security architecture | Boundaries and allowed flows drawn and justified | PR.IR-01 | PR.AC-05<br>PR.PT-04 | None mapped |
| T4.07 | Logging and monitoring are designed to detect the attack routes in the threat model | Control set, monitoring design | Each top attack route has a log source and an alert | PR.PS-04<br>DE.CM-01<br>DE.CM-09 | PR.PT-01<br>DE.CM-01<br>DE.CM-04<br>DE.CM-07 | 2400, 2415, 2425, 3100, 3101, 3102, 3202, 3204, (3107) |
| T4.08 | Backup and recovery are designed to meet the availability impact | Control set, BC/DR plan | Recovery objectives stated, backups protected from tampering | PR.DS-11<br>PR.IR-03 | PR.IP-04<br>PR.PT-05 | 2100, 2500, 2501, 2502, 2503, 2504, 2505, 2704, 4202, (2506) |
| T4.09 | Secure development practices are built into the delivery pipeline | Control set, pipeline configuration | Code review, dependency and static checks run on every build | PR.PS-06 | PR.IP-02 | 2400, 2401 |
| T4.10 | For each cloud service, the 14 NCSC Cloud Security Principles are split into provider and consumer responsibilities | Cloud shared responsibility table | Every principle has an owner and an evidence source | GV.SC-07<br>ID.AM-04 | ID.SC-02<br>ID.AM-04 | 1300, 1301, 1400 |
| T4.11 | Data flows across the boundary are drawn, including flows to suppliers and other capabilities | Security architecture, data flow diagram | Every flow has a source, destination, protocol and protection | ID.AM-03 | ID.AM-03 | (2320), (2411), (2427), (2428), (2429), (2430), (2507) |
| T4.12 | Physical access to equipment and media is controlled in line with the threat model | Control set | Who can touch what, and how that's enforced and recorded | PR.AA-06 | PR.AC-02 | 1500, 1502, 2422 |

## Step 5: Supply chain

| ID | Test | Source artefact | Good enough | CSF 2.0 | CSF 1.1 | Def Stan 05-138 |
|---|---|---|---|---|---|---|
| T5.01 | Suppliers and subcontractors are listed and ranked by how critical they are to the capability | Supplier register | Every supplier with access to data or the build, at least two tiers deep, with a criticality | GV.SC-04 | ID.SC-02 | 1400 |
| T5.02 | Measurable security requirements are in each contract and flowed down to subcontractors with the SAL | Contract schedules | Requirements a third party could check, not 'appropriate measures' | GV.SC-05 | ID.SC-03 | 1400 |
| T5.03 | Due diligence is completed before a supplier is contracted | Supplier due diligence record | Dated, proportionate to criticality | GV.SC-06 | - | 1400 |
| T5.04 | Organisational evidence (DCC, Cyber Essentials, Def Stan 05-138 profile) is checked for scope and date | Supplier evidence record | Certificate scope covers the people and sites doing the work | GV.SC-07<br>ID.RA-10 | ID.SC-02<br>ID.SC-04 | 1400 |
| T5.05 | Capability evidence for each supplier-delivered control is received and judged | Supplier evidence record | Specific to this capability, not a generic policy pack | GV.SC-07 | ID.SC-04 | 1400 |
| T5.06 | The integrity of hardware and software is checked before use | Control set, acceptance records | Signing, provenance or test evidence for components that matter | ID.RA-09 | PR.DS-08 | None mapped |
| T5.07 | Contracts require suppliers to report incidents and vulnerabilities within set times | Contract schedules | Times in hours or days, with a named contact | GV.SC-08 | ID.SC-05 | None mapped |
| T5.08 | Contracts cover exit: data returned or destroyed with certificates, and handover of what MOD needs | Contract schedules | Exit clause and certificate template agreed | GV.SC-10 | - | 1400 |
| T5.09 | Supplier security is re-checked through life, including notice of changes to subcontractors, hosting and locations | Supplier evidence record, review records | Evidence renewed on its expiry; changes notified before they happen | GV.SC-09 | ID.SC-04 | 1400 |
| T5.10 | Risks transferred to suppliers have named supplier owners who know they own them | Risk register, contract schedules | Supplier owner named per transferred risk, and acknowledged | GV.SC-02 | ID.AM-06 | 1400 |

## Step 6: Assure, verify, test

| ID | Test | Source artefact | Good enough | CSF 2.0 | CSF 1.1 | Def Stan 05-138 |
|---|---|---|---|---|---|---|
| T6.01 | Each control is tested against its statement, with a pass or fail record | Control test results | Test, date, result and evidence per control | ID.IM-02<br>GV.OV-03 | PR.IP-10 | 1205, 1206, 2403, 2503, 2505, 4103, 4105, (4201) |
| T6.02 | The ITHC is scoped from the threat model and risk register, and done by a CHECK provider or equivalent | ITHC scope, ITHC report | Each top risk traces to at least one test objective | ID.RA-01<br>ID.IM-02 | ID.RA-01<br>PR.IP-10 | 1200, 1201, 2402, 2403, 2503, 2505, 4103, 4105 |
| T6.03 | Every finding is mapped to a risk in the register, with a decision | Risk register | No separate remediation spreadsheet | ID.RA-06 | ID.RA-06<br>RS.MI-03 | 1200, 1201 |
| T6.04 | Fixes are retested, with evidence that they work | Retest evidence | Retest report or test record per fixed finding | ID.IM-02 | PR.IP-10 | 2403, 2503, 2505, 4103, 4105 |
| T6.05 | Detection and response are exercised against at least one top attack route | Exercise report | Alert seen, response timed, lessons recorded | ID.IM-02<br>DE.AE-02<br>RS.MA-01 | PR.IP-10<br>DE.AE-02<br>RS.RP-01 | 2403, 2503, 2505, 3104, 3109, 3110, 4103, 4105 |
| T6.06 | A restore from backup has been tested, and the restored data checked | Restore test record | Date, what was restored, how long it took, integrity check | PR.DS-11<br>RC.RP-03 | PR.IP-04 | 2504, 2505, (2506) |
| T6.07 | Business continuity and disaster recovery plans are exercised | BC/DR plan, exercise report | At least a tabletop, with actions | ID.IM-04<br>RC.RP-01 | PR.IP-09<br>RC.RP-01 | 2503, 4100, 4103, 4200 |
| T6.08 | The SRO has accepted residual risk, per risk, before MOD data is used or go-live | SRO decision record | Covered, proven, acceptable: one page per top risk, dated | GV.RR-01<br>ID.RA-06 | ID.RA-06 | 1101, 1103, 1200, 1201, 2601 |
| T6.09 | Test findings are shared with the Cyber Security Assessor | Assurance submission | A record of what was shared and when | GV.RM-05 | - | None mapped |
| T6.10 | An incident response plan covers triage, escalation, containment, who must be told and when, and recovery | Incident response plan | Names and times, not just roles; MOD and supplier contacts included | ID.IM-04<br>RS.MA-03<br>RS.MA-04<br>RS.CO-02<br>RS.MI-01<br>RC.RP-02 | PR.IP-09<br>RS.AN-04<br>RS.CO-02<br>RS.MI-01<br>RC.RP-01 | 2503, 4100, 4103, 4200 |
| T6.11 | Each control was verified in the design before it was built | Design review record | Review date, reviewer and outcome per control, or per design review | ID.IM-01 | PR.IP-10 | 2505, 3100, 4103, 4105, 4200 |

## Step 7: Through-life

| ID | Test | Source artefact | Good enough | CSF 2.0 | CSF 1.1 | Def Stan 05-138 |
|---|---|---|---|---|---|---|
| T7.01 | Security ownership is handed over to the Capability Owner with a walkthrough | Handover record | New owner can explain the security position unaided; run team has accepted it by name | GV.RR-02 | ID.AM-06 | 1102, 4104 |
| T7.02 | Alerts reach a named person, and response time has been tested | Monitoring runbook, exercise record | Named receiver, tested time from alert to human | DE.AE-06<br>RS.MA-02 | DE.AE-05<br>RS.AN-01 | 3104 |
| T7.03 | An inventory of components, including software versions and firmware, is generated and searchable | Component inventory | Generated from tooling, dated, searchable by component and version | ID.AM-01<br>ID.AM-02 | ID.AM-01<br>ID.AM-02 | 1300, 1301, 2423, (2310), (2322) |
| T7.04 | Vulnerabilities are triaged against the risk register and patched within the agreed times | Vulnerability and patch records | Time to patch measured against the contract | ID.RA-01<br>PR.PS-02 | ID.RA-01<br>PR.IP-12 | 1200, 1201, 2400, 2402, 2426 |
| T7.05 | The team can say whether it is exposed to a newly published vulnerability within a day, and has timed it | Zero-day playbook, drill record | Owner, searches, supplier clause, timed drill | ID.RA-08 | RS.AN-05 | 2402 |
| T7.06 | Every change gets a security impact check, and significant changes go back to step 2 | Change impact records | One line per change, significant ones flagged, run team's agreement noted where their work changes | ID.RA-07 | PR.IP-03 | 1200, 1201, (2404) |
| T7.07 | Reviews ask what has changed and record the decisions, at least quarterly and on defined triggers | Review records | Questions asked, answers and decisions recorded | GV.OV-03<br>ID.IM-03 | ID.RA-05<br>RS.IM-01 | 1205, 1206, 2503, 2505, 3100, 4103, 4105, 4200, (4201) |
| T7.08 | Evidence age is tracked, and most evidence refreshes automatically | Control set, evidence log | Age per control visible; level 3 and above from the current cycle | GV.OV-03<br>DE.CM-09 | DE.CM-04<br>DE.CM-07 | 1205, 1206, 2415, 3101, 3102, (4201) |
| T7.09 | The SRO sees a few measures tied to risks, with targets set from the appetite | Measures report | No average scores; gaps traced to risks | GV.OV-03 | - | 1205, 1206, (4201) |
| T7.10 | Lessons from incidents, tests and near misses are turned into recorded changes | Lessons record | Each lesson has a change and an owner | ID.IM-01<br>ID.IM-03 | RS.IM-01<br>RS.IM-02<br>RC.IM-01 | 2503, 2505, 3100, 4103, 4105, 4200 |
| T7.11 | An annual review checks across the Defence Lines of Development, including training and personnel | Annual review record | Each line considered, findings actioned | PR.AT-01<br>GV.RR-04 | PR.AT-01<br>PR.IP-11 | 2600, 2602, 2700, 2701 |
| T7.12 | Disposal is planned: data returned or destroyed with certificates, keys revoked, accounts closed | Disposal record | Plan exists before the out-of-service date | ID.AM-08 | PR.DS-03<br>PR.IP-06 | 1300, 1301, 2316, 2323, (2310) |

## A note on the 05-138 mapping data

`data/def-stan-05-138-csf.csv` holds each 05-138 control's ID, short name, profile levels, CSF IDs and CAF v3.1 IDs, taken from MOD's published Issue 4 mapping. It doesn't reproduce the requirement text: read that in the standard itself. A few IDs in the published mapping have obvious typing errors (for example `ID..AM-08`, `PA.AA-05`, `PT.AC-02`); those were corrected in the data file. The ones that couldn't be corrected with confidence are left as published and listed below, so nobody has to take our word for it.

- `1300 (1.1): PR.DS`
- `1301 (1.1): PR.DS`
- `2300 (2.0): PR.DS-03`
- `2310 (1.1): PR.DS`
- `2316 (1.1): PR.DS`
- `2323 (1.1): PR.DS`
- `2427 (1.1): DE.SE-01`
- `2428 (1.1): DE.SE-01`
- `2429 (1.1): DE.SE-01`
- `2430 (1.1): DE.SE-01`
- `2507 (1.1): DE.SE-01`
- `2704 (1.1): PR.IR-02`
- `2704 (1.1): PR.IR-03`
- `3100 (2.0): DE.CM-04`
- `3101 (2.0): DE.CM-04`
- `3102 (2.0): DE.CM-04`
- `3200 (1.1): DE.AE`
- `3200 (2.0): DE.AE-01`

## Sources

- NIST, *The NIST Cybersecurity Framework (CSF) 2.0*, CSWP 29, February 2024
- NIST, *Framework for Improving Critical Infrastructure Cybersecurity*, v1.1, April 2018
- MOD, *Def Stan 05-138 Issue 4 Mapping v1*, GOV.UK
- NCSC, *Cyber Assessment Framework*, v3.1, April 2022 (IDs only)
