> **Unofficial. Not MOD or NCSC endorsed.** All examples are notional. Any resemblance to a real programme would be deeply alarming.

# Appendix D: Policy notes, step by step

The chapters give you the policy in a few lines. This is the longer version, for when somebody asks "where does it say that?"

The tables summarise Industry Security Notice (ISN) 2023/09, *Secure by Design Requirements*, the public version of what MOD mandates in JSP 440 Leaflet 5C. They're summaries, not quotations, so read the notice itself before you rely on one. And check GOV.UK for any later notice before you rely on paragraph numbers. Policy moves; this book will lag it.

Under each table is a short note on which Cabinet Office principles and framework areas line up with that step. The exact control mappings are in [Appendix A](appendix-a-evidence-tests.md) and [Appendix B](appendix-b-lenses.md).

## Step 1: Context

Chapter: [1. Context](01-context.md).

| ISN 2023/09 | What it asks for | Who |
|---|---|---|
| Para 14 | A clearly documented context, purpose and mode of operation, handed to the Delivery Team Leader | Capability Sponsor |
| Para 14a-g | At minimum: what the capability is used for, risk appetite, high-level risks, who operates and supports it, how MOD data is accessed, stored and processed, the role of suppliers, and how it works end to end with its interdependencies | Capability Sponsor |
| Para 15 | An initial cyber security risk assessment, used by the Delivery Team Leader to plan security activity | Capability Sponsor |
| Para 16 | A defined and published risk appetite, derived from MOD's risk appetite statements | SRO |
| Para 17 | The capability registered with CyDR (the Directorate of Cyber Defence and Risk, in Defence Digital) | DTSL |

**Lines up with.** Cabinet Office principles 1 (*create responsibility for cyber security risk*) and 3 (*adopt a risk-driven approach*). Most of the Prepare step in NIST's Risk Management Framework (SP 800-37 Rev 2), particularly tasks P-9 to P-14 and P-18. NIST CSF's Govern and Identify functions (CSF 2.0) or Identify (CSF 1.1), and the governance and asset parts of Def Stan 05-138.

## Step 2: Plan

Chapter: [2. Plan](02-plan.md).

| ISN 2023/09 | What it asks for | Who |
|---|---|---|
| Para 19a-b | Appoint and fund a DTSL, and a wider security team where needed | Delivery Team Leader |
| Para 19c-d | Set up the security activities, including assurance and testing, and a continuous risk assessment approach for the whole lifecycle | Delivery Team Leader |
| Para 19e-f | Identify good practice controls, architecture and design, and make sure stakeholders understand the security outcomes | Delivery Team Leader |
| Para 19g-h | Embed security in governance, funding, delivery and engineering through life, and make sure handover to service includes the cost of keeping it secure | Delivery Team Leader |
| Para 20 | Everyone on the project is suitably qualified and experienced | All |
| Para 21a | Define the security approach: a risk assessment method suited to the capability, and a control framework, such as NIST, suited to its scope | DTSL |
| Para 21b-c | Record all security risks in the capability risk register in terms the business can decide on, and make sure stakeholders know their part | DTSL |
| Para 22 | Plan and document the security approach, keep it current for life, and hand it to the Capability Owner before service | Delivery Team Leader |

**Lines up with.** Cabinet Office principles 1, 3 and 9 (*embed continuous assurance*). The rest of the RMF Prepare step, especially tasks P-1 and P-2 (risk management roles and strategy) and P-7 (continuous monitoring strategy). CSF's governance outcomes: Govern in 2.0, parts of Identify in 1.1. For suppliers, the contract normally sets which Def Stan 05-138 level applies, and that becomes a mapped column against the same evidence.

## Step 3: Risk management

Chapter: [3. Risk management](03-risk-management.md).

| ISN 2023/09 | What it asks for | Who |
|---|---|---|
| Para 23 | Cyber risk management is how risk decisions get made and how the SRO knows what needs addressing | All |
| Para 24 | Risks actively managed throughout the lifecycle and kept within MOD's risk appetite | SRO |
| Para 25 | Risk analysis is continuous, and the project can evidence it | All |
| Para 26 | Risk assessments carried out, recorded in a risk register and regularly reviewed, including how the capability interacts with others | Delivery Team Leader |
| Para 27a-d | The register is kept through life, includes all controls that mitigate risks, names an accountable owner for every risk, and identifies risks that transfer into service | Delivery Team Leader |
| Para 28 | The register is available to specialist security teams, auditors such as CyDR and Defence Internal Audit, the Infrastructure and Projects Authority, and TLB security teams | Delivery Team Leader |
| Para 29 | Cyber risk reviewed with the DTL, and Cyber Security Assessors where needed, at a frequency that suits the risk and at least quarterly | DTSL |

**Lines up with.** Cabinet Office principle 3, with 1 for ownership and 9 for the reviews. RMF's system-level risk assessment (task P-14), carried on through the Monitor step. CSF's Identify function (ID.RA in both versions), with risk management strategy under Govern in 2.0. ISO/IEC 27001 clause 6.1.2. None of them tells you what your actual risks are. Only the threat model does.

## Step 4: Define security controls

Chapter: [4. Define security controls](04-define-controls.md), which also has the four design goals from Annex A.

| ISN 2023/09 | What it asks for | Who |
|---|---|---|
| Para 30 | Context and security goals drive the security architecture and the choice of proportionate controls | All |
| Para 31 | Design to NCSC good design guidance (Annex A), and default to MOD-approved architectural patterns and standard tooling where they exist | Delivery Team Leader |
| Para 32 | Find and reuse existing processes, standards and technologies rather than duplicating effort | All |
| Para 33 | Choose controls that make compromise and disruption hard, detection easy, and impact small | Delivery Team Leader |
| Para 34 | Controls proportionate to the criticality of the capability and its data. Frameworks such as NIST SP 800-53 or the ISO/IEC 27000 series can be used to find options | All |

**Lines up with.** The technology principles from the Cabinet Office: 4 (*design usable security controls*), 5 (*build in detect and respond security*), 6 (*design flexible architectures*), 7 (*minimise the attack surface*) and 8 (*defend in depth*). RMF's Select step, plus common control identification (task P-5). CSF's Protect and Detect functions, mostly.

## Step 5: Supply chain

Chapter: [5. Supply chain](05-supply-chain.md). The schemes the notice refers to have changed since 2023: see [Appendix E](appendix-e-supplier-schemes.md).

| ISN 2023/09 | What it asks for | Who |
|---|---|---|
| Para 35 | Recognise that capability security depends on the security requirements in the contract | All |
| Para 36 | Manage the supplier relationship and the risks suppliers pose to MOD data, and encourage a Secure by Design culture among suppliers | Delivery Team Leader, for the SRO |
| Para 37a-c | Handle supply chain risk in procurement and in every contract with suppliers that handle MOD data, provide services, or build capability: through-life security requirements, the DCPP processes, and evaluation of suppliers' security approach at tender | Delivery Team Leader |
| Para 38a | Clear, unambiguous through-life security requirements, including unencumbered return of data at contract end | Commercial Officer |
| Para 38b-d | DEFCON 658 or equivalent; a right to terminate after a breach (for example DEFCON 514); penalties, recovery and remedial actions for breaches | Commercial Officer |

**Lines up with.** Cabinet Office principle 2 (*source secure technology products*), with 3 for proportion. CSF's GV.SC (2.0) and ID.SC (1.1). CAF principle A4. Def Stan 05-138 is enterprise-wide, so it maps mostly to organisational assurance. NCSC's 12 supply chain security principles, in four stages (understand the risks, establish control, check your arrangements, continuous improvement), are the clearest public method, and Chapter 5 follows their shape.

## Step 6: Assure, verify, test

Chapter: [6. Assure, verify, test](06-assure-verify-test.md).

| ISN 2023/09 | What it asks for | Who |
|---|---|---|
| Para 39 | Show the SRO and the Cyber Security Assessor that risks are controlled and within appetite, across the lifecycle, before MOD data is used and before go-live | Delivery Team Leader |
| Para 40 | Coordinate with the relevant authorities where the capability interacts with third parties outside MOD | All |
| Para 41a | Verify security requirements and controls at the right design points in the lifecycle | Delivery Team Leader |
| Para 41b | Acceptance tests that assess the security controls and functions | Delivery Team Leader |
| Para 41c | Resolve non-conformances before the capability handles MOD data | Delivery Team Leader |
| Para 42 | Review and act on security test findings, including vulnerability analysis, and share them with Cyber Security Assessors for pan-Defence analysis | Delivery Team Leader |
| Para 43 | Where possible, make security testing repeatable, through automation or a bug bounty approach | Delivery teams (advisory) |

**Lines up with.** Cabinet Office principle 9, with 5 for the recovery and detection tests. RMF's Assess and Authorise steps. CSF's Identify (risk assessment and improvement) and Detect (continuous monitoring), with the tests themselves providing evidence for Protect. ISO/IEC 27001 clauses 9.1 and 9.2. Def Stan 05-138 is assessed at supplier level; your capability tests sit alongside it, not inside it.

### Lines of assessment

MOD talks publicly about a second line. The first follows from who owns the risk. The third is my experience, not something I can point to in a public document.

| Line | Where it comes from |
|---|---|
| First: delivery team and SRO | ISN 2023/09 makes the delivery team responsible and the SRO accountable |
| Second: Cyber Security Assessors in CySAAS, part of CyDR | CyDR lists "Second Line Assessments of selected projects" on GOV.UK. ISN 2023/09 says the Cyber Security Assessor is "responsible for independent assessment" of delivery teams' adherence to SbD. A footnote in the ISN says the role took over from the old accreditors |
| Third: independent third party | The author's experience |

## Step 7: Through-life

Chapter: [7. Through-life](07-through-life.md). Some earlier paragraphs only bite now, so they're here too.

| ISN 2023/09 | What it asks for | Who |
|---|---|---|
| Para 44 | "Security does not stop once the capability is deployed." Keep assessing security performance and fix vulnerabilities quickly | All |
| Para 45 | Take a whole-life approach to security using the Defence Lines of Development, build a culture of learning from experience, and show you're actively improving | SRO |
| Para 46 | Continuously reassess risks against functional changes, vulnerabilities and threats, and set up a mechanism to maintain the security posture | Capability Owner and Delivery Team Leader, for the SRO |
| Para 22 | Hand the security approach over to the Capability Owner before service | Delivery Team Leader |
| Para 27d | Identify the risks that transfer into service | Delivery Team Leader |
| Para 29 | Review cyber risk at a frequency that suits the risks, at least quarterly | DTSL |

**Lines up with.** Cabinet Office principles 9, 10 (*make changes securely*) and 5. RMF's Monitor step, and the loop back to the start whenever something changes. CSF's Detect, Respond and Recover functions, with improvement outcomes under Identify. CAF objectives C and D. ISO/IEC 27001 clause 10. Different labels, same job: keep watching, keep fixing, keep improving.

## CAAT guidance

Chapter: [8. Measuring it](08-measuring-it.md). CAAT is the Cyber Activity and Assurance Tracker.

| Source | What it says | What it doesn't say |
|---|---|---|
| MOD, *Assess your risk* | Assess at least every three months, and after changes, new threats or a breach. Two question sets: 54 questions based on the NIST RMF *Prepare* step for the foundation stage, and 108 based on NIST CSF for development and in service | How to score an answer |
| MOD, *Assess your risk* | The 108 security outcomes are the goals to aim for. Each assessment needs an action plan with named owners and dates | What level each outcome should reach |
| MOD, *Assess your risk* | The SRO reviews and endorses reports through a statement of assurance. Only endorsed reports go to major milestones such as business case reviews or Authorisation to Operate | What the SRO should check before endorsing |
| MOD, *CAAT maturity assessments* | The delivery team lead is responsible for the assessment. Evidence is linked, not uploaded: at minimum title, version, date and where it's stored | What counts as good enough evidence for a given level |
| MOD, *CAAT maturity assessments* | The tracker "does not provide assurance or validation of your actions" | Anything else on this |
| ISN 2023/09 paras 29 and 39 | Review cyber risk at least quarterly. Show the SRO that risks are controlled and within appetite | How a maturity score shows that |

**How the rubric compares.** Chapter 8's rubric is framework-neutral: it scores any control, whatever its index reference. NIST CSF has Implementation Tiers (Partial, Risk Informed, Repeatable, Adaptive), but they describe an organisation's overall approach to cyber risk, not individual outcomes. Scoring each CSF outcome on a tier-like scale is a local adaptation, which is fine, as long as you know it is one. CAF takes a different approach: each outcome is achieved or not achieved (or, for many of them, partially achieved), judged against indicators of good practice. That's much closer to the rubric's pass/fail tests, and if your capability also reports against CAF, the evidence is the same. The CMMI family is where most people's idea of "levels" comes from. Its lesson that still holds is that each level should be defined by what you can observe, not what you aspire to.

**Behind the author's view on CAF.** Chapter 8 argues that CAF would suit the In-Service assessment better than CSF. That's opinion. This is what it rests on:

| Source | What it says |
|---|---|
| NIST, *CSF 2.0* | Tiers describe the rigour of an organisation's risk governance and management. The implementation examples are notional, and not a baseline of required actions |
| NCSC, *CAF v4.0* | Normally all the "achieved" indicators should be present, and one "not achieved" indicator is enough to miss. The indicators inform expert judgement and aren't a checklist. CAF is aimed at organisations responsible for essential functions |
| NCSC, *CAF v4.0* | A profile sets which outcomes matter most and what level each should reach. The body overseeing the sector sets it, not NCSC |
| Government Security Group, *GovAssure* | Government organisations assess each in-scope critical system against a CAF profile, Baseline or Enhanced. It covers systems up to OFFICIAL only |
| MOD, *Def Stan 05-138 Issue 4 Mapping* | Links the supplier controls to CAF v3.1, not the current v4.0 |
| MOD, *Assess your risk* and *CAAT maturity assessments* | Two question sets for different stages. Neither page says whether answers carry over from one to the other |

## Legacy systems

Chapter: [The legacy lane](legacy-lane.md).

| Source | What it says about legacy | What it doesn't say |
|---|---|---|
| MOD Secure by Design guidance, *Who needs to do this* | If your capability has an existing security accreditation, you need to move to Secure by Design before it expires | How to do it, or what's different from a new capability |
| MOD guidance, *Capability registration* | Capabilities already registered on DART (the old assurance tool) are migrated to CAAT automatically | Migrating the record isn't the same as assessing the risk |
| MOD guidance, *CAAT maturity assessments* | In-service capabilities use the In-Service question set, based on NIST CSF. Not every CSF control is needed, depending on the risk assessment | How to score controls a legacy system can't meet |
| Dstl, *Secure by Design Problem Book* (GOV.UK) | Names technical debt in legacy platforms, capabilities in service for decades, and design assumptions forgotten over time as open problems | It's a call for research, not an answer |
| Cabinet Office, *Legacy IT Risk Assessment Framework* (GOV.UK) | A cross-government method for scoring how "legacy" an asset is: seven likelihood criteria and six impact criteria | It measures technical health, not security design, and it isn't an SbD method |
| NIST SP 800-37 Rev 2, section 2.2 | Organisations can enter the Risk Management Framework at whichever step suits the current state of the system | It's generic, and American |

**Lines up with.** Legacy doesn't need a different framework. Under NIST CSF 2.0, legacy issues concentrate in ID.AM-08 (assets managed throughout their life cycle), PR.PS-02 and PR.PS-03 (software and hardware maintained, replaced and removed according to risk), PR.IR-01 (networks protected from unauthorised logical access) and DE.CM-01 (networks monitored). Containment usually leans on the last two to make up for the first three.
