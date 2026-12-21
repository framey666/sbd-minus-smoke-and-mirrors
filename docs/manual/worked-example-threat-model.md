> **Unofficial. Not MOD or NCSC endorsed.** All examples are notional. Any resemblance to a real programme would be deeply alarming.

# Worked example 1: threat modelling a maintenance tracker

> **Notional example.** SPANNER, its supplier, its users, its threat actors and its risks are all invented. The system is deliberately ordinary, so the method shows through, but no real MOD system, supplier or threat assessment sits behind it. The technique IDs come from the public MITRE ATT&CK knowledge base. **Draft for author review.**

The trebuchet, the drone and the goat are good for making a point. They're less good for showing a full threat model end to end, because nobody has ever had to secure a telepathic witch.

So here is something you'll actually meet: a cloud-hosted maintenance tracking system with tablets in the field, a supplier running it, and a cable into a database that is older than some of the engineers using it. Every part of this example is boring on purpose. Boring systems are where most of the real risk lives, because nobody thinks they're worth a threat model.

This page follows Chapter 3's steps 1 to 4 (categorise, assess the threat, model the threat, write the risks) and stops at the hand-off to the risk register. [Worked example 2](worked-example-lenses.md) runs the book's lens scripts over the same system.

## The system, in one paragraph

**SPANNER** (System for Planning And Noting Necessary Equipment Repairs; the acronym came first, the words were fitted afterwards, as is traditional) tracks scheduled and corrective maintenance on a fleet of land equipment. Yes, the trebuchets are on it. Field engineers use issued tablets to pick up work orders, record what they did and sign jobs off, often from a vehicle park with patchy signal, so the app works offline and syncs later. Planners in depots use a web front end on the MOD network. The application is built and operated by a supplier, Sprocket & Daughters Ltd, on a large commercial cloud platform. Parts stock comes from a legacy on-premises inventory database, known to everyone in stores as Doris, which SPANNER reads from and writes reservations to over a site-to-site VPN. Engineers sign in through MOD's corporate identity service. The SRO is the head of equipment support; the DTSL is shared with two other projects.

That paragraph is the step 1 context statement, shrunk. If you can't write yours this short, the threat model will struggle too.

## Part 1: what matters, and why

Before asking how anyone attacks it, decide what you'd be upset to lose. Three levels, one line of reasoning each.

| Asset | C | I | A | Why |
|---|---|---|---|---|
| Maintenance records and sign-offs | Low | **High** | Medium | A false "job done" can put unsafe equipment back into use. This is the crown jewel, and it's integrity, not secrecy |
| Fleet availability view (what's fit, what's not) | **High** | Medium | Medium | One record is dull. All of them together show which units can't deploy. Aggregation raises the impact |
| Parts reservations and stock levels (Doris) | Low | High | Medium | Wrong stock data means wrong or missing parts fitted, and Doris also feeds other systems |
| Engineer identities and work history | Medium | Medium | Low | Personal data: names, locations, performance. DPIA needed |
| Supplier admin and pipeline accounts | High | High | Medium | Not data in themselves, but they're the keys to everything above |
| Tablets | Medium | Medium | Low | Hold an offline cache of work orders and equipment locations |

Availability is mostly Medium because the fallback is paper job cards, which engineers can still use for a few days, with some grumbling. The SRO has said so in writing. That single sentence moves a lot of risk out of the "panic" column.

Two things to notice. First, the most important property is integrity, which most templates under-weight because they start from confidentiality. Second, the high confidentiality rating comes from *aggregation*, not from any single record. Whether that aggregation changes how the data must be handled is a question for the SRO and the data owner, not the DTSL. It's flagged below.

## Part 2: who might bother

| Actor | Interest in SPANNER | Capability (assumed) | Most likely route |
|---|---|---|---|
| Hostile state | Fleet availability picture; a quiet foothold in the supplier or the MOD estate | High; patient; targets suppliers | Supplier admin accounts, build pipeline, then pivot |
| Criminal group | Ransom. Doesn't care what the data is, only that you'll pay to get it back | Medium to high; commodity tools, bought access | Phished credentials, supplier tenancy, backups |
| Insider under pressure | Not malice: closing jobs to hit a readiness target, or avoiding a cold job on a Friday | Low technical skill, high legitimate access | Signing off work not done ("pencil-whipping") |
| Opportunist thief | The tablet, as a tablet | Low | Theft from a vehicle |
| Accident | None | Plenty | Offline sync overwrites a newer record; a planner bulk-edits the wrong fleet |

All of this is assumption, written down so someone can disagree with it. The Capability Owner has been asked whether a focused threat assessment exists for equipment support systems. Until it arrives, the assumptions stand, with a date on them.

The insider row is the one teams leave out, because it feels rude. It shouldn't be left out. In maintenance systems, a well-meaning person under time pressure is a far more likely source of a false record than a foreign intelligence service. Writing it down isn't an accusation. It's how you end up designing a sign-off that makes the honest path the easy path.

## Part 3: the picture

Take the boundary diagram from the step 1 context statement, draw a box round each party's territory, and number every arrow that crosses a box. Those are the flows worth arguing about.

```mermaid
flowchart LR
    subgraph FIELD[Field: MOD]
        TAB[Engineer tablet<br/>offline cache]
    end
    subgraph MODNET[MOD network]
        IDP[Corporate identity<br/>service]
        WEB[Planner browser]
        DORIS[(Doris: legacy<br/>inventory database)]
        DASH[Readiness dashboard]
        MDM[Tablet management]
    end
    subgraph CLOUD[Supplier tenancy on commercial cloud]
        API[SPANNER app and API]
        DB[(Maintenance records)]
        BAK[(Backups)]
        CON[Inventory connector]
        LOGS[(Audit logs)]
    end
    subgraph SUP[Sprocket and Daughters Ltd]
        ADM[Support admins]
        PIPE[Build pipeline]
    end
    TAB -- "F1 work orders and sign-offs, 4G or depot Wi-Fi" --> API
    TAB -- "F2 sign-in" --> IDP
    IDP -- "F2 token" --> API
    WEB -- "F3 planning" --> API
    API --> DB
    DB --> BAK
    CON -- "F4 stock reads and reservations, site-to-site VPN" --> DORIS
    API --> CON
    ADM -- "F5 privileged support access" --> API
    PIPE -- "F6 app releases" --> API
    PIPE -- "F6 tablet app build" --> MDM
    MDM -- "F6 push to tablets" --> TAB
    API -- "F7 fleet availability export" --> DASH
    API --> LOGS
    LOGS -. "F8 no MOD feed yet" .-> ADM
```

How to read it: each box is a trust boundary, where control passes from one party to another. Each numbered arrow crosses at least one. The commercial cloud provider underneath the supplier's tenancy is a party too, but it's covered by the provider's own assurance and the shared responsibility model. It gets one line below, not its own box, because SPANNER can't change anything about it except which services it uses.

Flow F8 is drawn dotted on purpose. The audit logs go to the supplier, and MOD can't see them. That's not a risk in its own right. It's a weakness that makes several risks worse, and you'll see it turn up as a *cause* below. Remember Chapter 3: don't write missing controls as risks.

## Part 3, continued: walking the flows

For each flow, run STRIDE as a prompt list and keep the threats that a real actor from Part 2 would plausibly attempt. Don't fill every cell for the sake of it. An empty cell with a reason is better than an invented threat.

| ID | Flow | STRIDE | Threat | Actor |
|---|---|---|---|---|
| TH01 | F1 | Spoofing | A stolen or shared tablet is used to sync and sign off jobs as someone else | Thief, insider |
| TH02 | F1 | Information disclosure | Work orders and equipment locations read from a stolen tablet's offline cache | Thief, then whoever buys it |
| TH03 | F1 | Repudiation, tampering | An engineer signs off work not done, and the record can't show who, when or where | Insider under pressure |
| TH04 | F1 | Tampering | An offline tablet syncs late and silently overwrites a newer record | Accident |
| TH05 | F2 | Spoofing | Engineer or planner credentials phished, or approved through repeated sign-in prompts | Criminal, hostile state |
| TH06 | F5 | Elevation of privilege | A supplier admin account is compromised, giving full control of the tenancy | Criminal, hostile state |
| TH07 | F6 | Tampering | Malicious code added through the supplier's build pipeline, reaching the app and every tablet | Hostile state |
| TH08 | F4 | Elevation of privilege | A compromised app or connector is used to reach Doris and the MOD network around it | Hostile state, criminal |
| TH09 | F4 | Tampering | Stock or reservation records in Doris altered through the connector | Hostile state, accident |
| TH10 | F4 | Information disclosure | The connector's database credentials are stored in plain text in its configuration | Anyone who gets into the tenancy |
| TH11 | DB, backups | Denial of service, tampering | Records and backups encrypted or deleted, because both sit in the same tenancy | Criminal |
| TH12 | F7, DB | Information disclosure | The full fleet availability picture copied out in bulk | Hostile state |
| TH13 | F3 | Elevation of privilege | A planner account can edit records for fleets it doesn't plan | Accident, insider |
| TH14 | Cloud platform | Denial of service | A regional outage at the cloud provider takes SPANNER offline | Accident |

Fourteen threats from eight flows is about right for a system this size. If you've got sixty, you've probably copied a library. If you've got four, you probably skipped the supplier.

Some deliberate gaps, with reasons, because "every arrow has a risk or a written reason" is the good-enough test:

| Flow or threat | Why it isn't taken further |
|---|---|
| F2 tampering with tokens in transit | Inherited from MOD's identity service, which has its own assurance. Recorded as an inherited control, not re-analysed here |
| F3 information disclosure | Planners are on the MOD network and already cleared for what they see. Covered by TH13 for the part that matters |
| F7 tampering | The dashboard is read-only and redrawn every hour. A tampered export would be overwritten before anyone acted on it |
| TH14 cloud outage | Tolerated. Paper fallback exists, and the SRO has accepted up to five working days of outage in writing |

## Part 3, continued: sequencing the routes that matter

Not every threat needs an attack sequence. Pick the two or three routes that would do the most damage, and walk them step by step using MITRE ATT&CK tactics. The point is to see where you'd *notice* and where you'd *stop* it, so the controls go in the right places and the testers get a real scenario.

### Route A: through the supplier's front door (TH05, TH06, TH11)

A criminal group buys or phishes a supplier support admin's credentials, gets in, finds the backups, and encrypts everything.

```mermaid
flowchart LR
    A1["Initial access<br/>T1566 Phishing<br/>T1078.004 Cloud accounts"] --> A2["Credential access<br/>T1621 MFA request<br/>generation"]
    A2 --> A3["Persistence<br/>T1098.001 Additional<br/>cloud credentials"]
    A3 --> A4["Discovery<br/>T1526 Cloud service<br/>discovery"]
    A4 --> A5["Impact<br/>T1490 Inhibit system<br/>recovery"]
    A5 --> A6["Impact<br/>T1486 Data encrypted<br/>for impact"]
    S1{{Stop: phishing-resistant MFA<br/>and just-in-time admin}} -.-> A2
    D1{{Notice: MOD sees admin<br/>activity and new credentials}} -.-> A3
    S2{{Stop: backups immutable<br/>and in a separate account}} -.-> A5
```

What this shows. The attack only works because three things line up: a standing admin account, a sign-in that can be approved by a tired person tapping "yes", and backups the attacker can reach. Break any one and the route fails or becomes noisy. Today MOD would find out about step A3 roughly when the supplier tells them, which is the F8 weakness doing its damage.

### Route B: from the cloud to Doris (TH08, TH09, TH10)

A hostile state gets a foothold in the SPANNER app, perhaps through Route A or an unpatched component, and uses the connector to step into the MOD estate.

```mermaid
flowchart LR
    B1["Initial access<br/>T1190 Exploit public-facing<br/>application"] --> B2["Credential access<br/>T1552.001 Credentials<br/>in files"]
    B2 --> B3["Lateral movement<br/>T1021 Remote services<br/>over the VPN"]
    B3 --> B4["Discovery<br/>T1046 Network service<br/>discovery"]
    B4 --> B5["Impact<br/>T1565.001 Stored data<br/>manipulation in Doris"]
    S1{{Stop: credentials in a<br/>credential vault, least privilege}} -.-> B2
    S2{{Stop: connector can only make<br/>named calls, no general VPN route}} -.-> B3
    D1{{Notice: unusual queries and<br/>connections from the connector}} -.-> B4
```

What this shows. The VPN was set up as a network pipe because that was quickest, and the connector's account was given broad rights because Doris doesn't do fine-grained permissions. Together they make SPANNER a bridge into the MOD network. This is also a legacy problem: Doris can't be patched easily, so the controls have to sit around her, not on her. See [The legacy lane](legacy-lane.md).

### Route C: the Friday afternoon sign-off (TH03, TH04)

This one doesn't fit ATT&CK, and that's the lesson. ATT&CK catalogues adversary techniques. An engineer closing a job they meant to finish on Monday isn't an adversary, and a sync bug isn't either. You could force-fit T1565.001 (stored data manipulation), but it would hide the real question, which is about process design.

```mermaid
flowchart LR
    C1[Job overdue,<br/>readiness target looming] --> C2[Engineer signs off<br/>on tablet, offline]
    C2 --> C3[Tablet syncs on Monday,<br/>record now says done]
    C3 --> C4[Equipment shown fit<br/>and issued]
    S1{{Stop: safety-critical tasks need<br/>a second person to countersign}} -.-> C2
    D1{{Notice: sign-off location and time<br/>checked against the equipment}} -.-> C3
```

For non-adversarial integrity failures, sequence the process instead. The controls are as much about the job design (a countersign, a sensible target) as about technology.

## Part 4: from threats to risks

Now turn the routes into risk statements in Chapter 3's format: cause, actor, event, impact. Several threats usually fold into one risk. That's fine, and it's why the threat IDs are carried across: the trace has to survive.

Candidate controls are given with their NIST CSF 2.0 IDs, because CSF is the book's index. They're candidates. Step 4 decides; the SRO owns the decision.

| Risk | Statement | Threats | Priority | Candidate controls (CSF 2.0) |
|---|---|---|---|---|
| R1 | Because tablet sign-off isn't tied to a named engineer, a time and the equipment, and offline syncs can overwrite newer records, an engineer under pressure or a sync fault could record maintenance that wasn't done, leading to unsafe equipment returned to use | TH01, TH03, TH04 | High | Individual sign-in and re-authentication at sign-off (PR.AA-01, PR.AA-03); second-person countersign for safety-critical tasks (PR.AA-05); append-only record history (PR.DS-01, PR.PS-04); sync conflicts queued for review, never silently resolved (PR.DS-01); sign-off checks reviewed by supervisors (DE.CM-03) |
| R2 | Because supplier admins hold standing privileged access, sign in with approvable push prompts, and backups sit in the same tenancy, a criminal group or hostile state that phishes one admin could encrypt or delete records and backups, leading to loss of maintenance history and a fleet that can't be shown safe to use | TH05, TH06, TH11 | High | Contract requirements for supplier access (GV.SC-05); phishing-resistant MFA (PR.AA-03); just-in-time admin access approved by MOD (PR.AA-05); immutable backups in a separate account, restore tested (PR.DS-11, RC.RP-03); MOD visibility of supplier admin activity (DE.CM-06, PR.PS-04) |
| R3 | Because the connector reaches Doris over a general-purpose VPN with a broadly privileged account whose password sits in plain text, an attacker who compromises the app could reach Doris and the MOD network around her, leading to corrupted stock records and a foothold in the MOD estate | TH08, TH09, TH10 | High | Replace the VPN pipe with a brokered interface allowing only named calls (PR.IR-01); least-privilege service account (PR.AA-05); credentials in a credential vault, rotated (PR.AA-01); Doris segmented from the wider network (PR.IR-01); connector activity monitored (DE.CM-01, DE.CM-09) |
| R4 | Because SPANNER holds the live availability of the whole fleet in one place, a hostile state with access could map which units can't deploy, leading to operational disadvantage | TH12, TH13 | Medium, pending the aggregation decision | SRO and data owner decide how the aggregate is handled (ID.AM-07); role-based access by fleet (PR.AA-05); exports limited to what the dashboard needs (PR.DS-01); bulk-read alerts (DE.CM-09) |
| R5 | Because the supplier builds both the app and the tablet client, a hostile state that compromises the build pipeline could ship malicious code to the back end and every tablet, leading to tampered records or a foothold on MOD devices | TH07 | Medium | Secure development requirements in the contract, including a software bill of materials (GV.SC-05, PR.PS-06); signed builds checked before MOD's tablet management will deploy them (PR.PS-02); supplier assurance at step 5 (GV.SC-07) |
| R6 | Because tablets keep an offline cache of work orders and locations, a thief could read where equipment is and what state it's in, leading to minor disclosure and possible misuse of the device | TH01, TH02 | Low | Managed devices with encryption and remote wipe (PR.PS-01, PR.DS-01); offline cache limited to the engineer's own jobs and a few days (PR.DS-01) |

Two things are worth pointing out.

R1 is the highest risk, and no attacker appears in it. If your threat model only finds foreign intelligence services, look again. The everyday failure is usually worse and much more likely.

F8, the missing log feed, appears in no risk statement, yet it's in the controls for R2 and R3 (DE.CM-06, DE.CM-01). That's the right place for it. A missing control is a reason a risk is likely or hard to spot. It isn't the risk.

## What the threat model hands on

| To | What | Why |
|---|---|---|
| Step 3 risk register | R1 to R6, with threat IDs, for scoring, owners and treatment | The register needs a cause and an actor for every risk, and this is where they come from |
| SRO | The aggregation question in R4, and confirmation of the five-day paper fallback | Both are decisions about appetite, not technical questions |
| Step 4 controls | The candidate controls, already placed on the flows they protect | Controls land where the routes are, not where a template puts them |
| Step 5 supply chain | R2 and R5, with what to ask Sprocket & Daughters to evidence | Supplier admin access and the build pipeline are where the supplier's assurance matters most |
| Step 6 testing | Three scenarios for a threat-led ITHC (below) | The test scope comes from the routes, not from whoever shouts loudest |
| DPIA | Engineer identities and work history | Personal data, and location tracking raises the stakes |

### The test scope it produces

This is the payoff. Instead of "scan everything and check the firewall", the ITHC provider gets three questions:

1. **Route A.** Starting from a phished supplier support account, can the tester reach admin rights without MOD's approval? Can they reach or delete the backups? Does MOD see it happen, and how quickly?
2. **Route B.** Starting from code execution in the SPANNER app, what can the tester reach through the connector? Anything on the MOD side beyond the named calls is a finding.
3. **Route C and R6.** With a tablet in hand, can a tester sign off a job as someone else, or sign off a safety-critical task alone? What can they read from a locked, lost device?

Each finding then traces back to a risk and a control, and the retest checks the same route. That's the closed loop from Chapter 6, and [worked example 3](worked-example-remediation.md) shows it running.

## Assumptions to check

These are the bits most likely to be wrong, and the first things a reviewer should poke at.

| Assumption | If it's wrong |
|---|---|
| Paper job cards work for five working days | Availability rises to High, and TH14 can't simply be tolerated |
| Doris can't support fine-grained permissions | R3 gets a cheaper control: fix the account, not the architecture |
| MOD's identity service supports phishing-resistant MFA for engineers on tablets | R2 and TH05 need a different answer for field users |
| The supplier will agree to just-in-time access and a log feed to MOD | R2 stays High, and step 5 becomes a contract negotiation |
| No focused threat assessment exists for equipment support systems | If one does, it replaces the Part 2 table and may change likelihoods |

## Good enough check

Against Chapter 3's test for a threat model:

- A dated diagram with trust boundaries and numbered data flows: yes.
- Every risk sits on a flow: yes, through its threat IDs.
- Every flow has a risk or a written reason: yes, including the four deliberate gaps.
- The worst routes are sequenced, showing where to stop and notice them: yes, A, B and C.
- Assumptions are stated and dated, with an owner to check them: stated; owner and date to be added when the DTSL picks this up.

It took about a day to draw this up, with the supplier's lead engineer in the room for the morning. It isn't finished; threat models never are. It's good enough to score, to decide on, and to test against. That's the bar.
