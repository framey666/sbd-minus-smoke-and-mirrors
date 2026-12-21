> **Unofficial. Not MOD or NCSC endorsed.** All examples are notional. Any resemblance to a real programme would be deeply alarming.

# Worked example 2: running the lenses over SPANNER

> **Notional example.** SPANNER, Sprocket & Daughters Ltd, the scores, the evidence and every decision below are invented. The 05-138 control numbers and names come from MOD's published Issue 4 mapping, the CSF IDs from NIST's public framework, and the CAF v3.1 IDs from the same MOD mapping.

[Worked example 1](worked-example-threat-model.md) ended with six risks, R1 to R6, and a list of candidate controls with CSF 2.0 IDs next to them. Good. Now three people want three different things from that list, all by Thursday:

- **The SRO** has to sign a statement of assurance before SPANNER goes into service, and wants to know what they're actually accepting.
- **The DTSL**, who is shared with two other projects and has a CAAT review due, needs to know what to score, against what target, and what evidence to ask for.
- **Sprocket & Daughters** have asked, quite reasonably, "what evidence do you want from us?" They already work to Def Stan 05-138 at Level 2 (notionally) and would rather not do everything twice.

The traditional answer is three spreadsheets, maintained by three people, disagreeing with each other by March. This page does it with two short lists and one script instead. That's *map once, comply many* in practice: one version of the truth, three ways of looking at it.

```mermaid
flowchart LR
    R[spanner-risks.csv<br/>6 risks, impact 1 to 5] --> L
    C[spanner-controls.csv<br/>24 controls, CSF IDs,<br/>scores, evidence] --> L
    T[Book's evidence tests<br/>Appendix A] --> L
    D[05-138 controls and<br/>CSF links, MOD mapping] --> L
    L{{lens_capability.py}} --> V1[SRO view<br/>per risk: what's short]
    L --> V2[CAAT view<br/>per CSF outcome:<br/>target, score, tests]
    L --> V3[Supplier view<br/>per control: which 05-138<br/>evidence to reuse]
    V1 --> P1([SRO: decide])
    V2 --> P2([DTSL: score CAAT])
    V3 --> P3([Sprocket: send evidence])
```

## Part 1: write two lists

The lens doesn't need anything clever. It needs the risk register and the control list from worked example 1, as two plain CSV files. Excel, LibreOffice or Notepad will do.

**The risks** ([spanner-risks.csv](../files/examples/spanner-risks.csv)), one row each. The only new columns are the impact on the Chapter 3 scale and a yes or no for "is the threat capable and adapting?", because those two set the targets in Chapter 8.

```
risk,short_name,priority,impact,capable_adapting_threat,threats
R1,False maintenance sign-off returns unsafe equipment to use,High,5,no,TH01; TH03; TH04
R3,Connector used as a bridge into Doris and the MOD network,High,5,yes,TH08; TH09; TH10
R6,Stolen tablet's offline cache read,Low,2,no,TH01; TH02
```

R1 and R3 both have impact 5, but only R3 has an adversary who will keep trying. R1's culprit is a tired engineer on a Friday, who isn't adapting, just going home.

**The controls** ([spanner-controls.csv](../files/examples/spanner-controls.csv)), one row each, with the risks it treats, who delivers it, its CSF 2.0 IDs, today's score on the Chapter 8 rubric, and the evidence behind that score.

```
control,risks,delivered_by,control_text,csf_2_0,score,evidence
C02,R1,MOD,Second-person countersign for safety-critical tasks,PR.AA-05,1,Agreed at the design review; not yet built into the app
C10,R2,Shared,MOD visibility of supplier admin activity,DE.CM-06; PR.PS-04,0,No log feed to MOD yet (flow F8)
C23,R6,MOD,"Managed tablets with encryption and remote wipe (inherited from MOD tablet management)",PR.PS-01; PR.DS-01,3,Tablet management service's compliance reports from the last two quarters
```

Three things to notice. The evidence column is where the honesty lives: if you can't fill it in, the score is 1 at most. C23 is the only control at 3, because it's inherited from a service that has been running for two quarters and has the records to prove it. And every control names a risk. That last one isn't optional, as you'll see.

Drawing up both lists took the DTSL and Sprocket's lead engineer about an hour, most of it spent agreeing that C08 was a 1 and not a 2. (It was a 1. There's a written process for just-in-time access, but the standing admin accounts still exist. A process nobody has switched on is a design note.)

## Part 2: run it

From the book's folder:

```
python lens/lens_capability.py spanner L2
```

`spanner` is the name at the front of the two files. `L2` is Sprocket's contracted 05-138 level. That's it. No packages, no internet, no admin rights; the script reads the two lists and the book's own data files, prints three tables and writes three CSV files to `lens/output`. It's about 300 lines of plain, commented Python, so you can read the whole thing before you trust it.

If something in your lists doesn't add up, it tells you in plain words and writes nothing. Here's what happened when C05 lost its risk and someone typed PR.IR-1 instead of PR.IR-01:

```
Found some problems, so nothing was written:
  - C05 treats no risk. No risk, no control: trace it to one, or take it out
  - C11: PR.IR-1 is not a CSF 2.0 ID
```

The first message is the book's rule about traceability, enforced by a script. A control with no risk or requirement behind it isn't a control. It's a cost.

No Python on your work machine? Normal, and fine. Everything below is already worked out, and the three output lists are downloadable at the end of this page. Edit the CSVs in Excel and rebuild somewhere you're allowed to.

## The SRO view: what you're accepting

This is the one that matters most, so it goes first. One row per risk. Each control lands in one of three columns.

<!-- begin: sro -->
| Risk | Priority | Short now: fix before service (score / due) | On track: climb in service | At target |
|---|---|---|---|---|
| R1 False maintenance sign-off returns unsafe equipment to use | High | C02 Second-person countersign for safety-critical tasks (1 / 2); C04 Sync conflicts queued for review, never silently resolved (1 / 2); C05 Sign-off checks reviewed by supervisors (0 / 2) | C01, C03 | - |
| R2 Supplier admin phished; records and backups encrypted | High | C08 Just-in-time admin access approved by MOD (1 / 2); C10 MOD visibility of supplier admin activity (0 / 2) | C06, C07, C09 | - |
| R3 Connector used as a bridge into Doris and the MOD network | High | C11 Brokered interface allowing only named calls to Doris (1 / 2); C12 Least-privilege service account on Doris (1 / 2); C15 Connector activity monitored (1 / 2) | C13, C14 | - |
| R4 Fleet availability picture mapped by a hostile state | Medium | C16 SRO and data owner decide how the aggregate is handled (1 / 2); C19 Bulk-read alerts (0 / 2) | - | C17, C18 |
| R5 Malicious code shipped through the supplier's build pipeline | Medium | None | C20, C21, C22 | - |
| R6 Stolen tablet's offline cache read | Low | None | - | C23, C24 |
<!-- end: sro -->

**Why two numbers, not one.** Each control has a *target*, set from the worst risk it treats using Chapter 8's table: impact 5 with an adapting threat gives 4 (R3's controls), impact 5 or 4 otherwise gives 3, impact 3 gives 2, and so on. But level 3 needs records from two review cycles, and a system that isn't in service yet hasn't had any. So before service, nothing can honestly score above 2. The lens works out what's *due now* (the target or 2, whichever is lower) and sorts every control into:

| Column | Means | Who acts |
|---|---|---|
| Short now | Below what step 6 can and should prove. Fix it, or accept it with a condition, before service | SRO decides; delivery team fixes |
| On track | At 2, owned, traced and tested. The climb to 3 or 4 comes from running it in service | Step 7, the in-service team |
| At target | Done, for now. Keep the evidence fresh | Whoever owns the evidence |

This is the sentence that saves a lot of pain at entry to service: *a target of 3 is a through-life target, not a gate.* Asking a new system to score 3 before it's run is asking someone to make up two cycles of records. And people do.

**What the SRO did with it.** The SRO read six rows, not 24, and made four decisions. All notional:

| Risk | Decision | Condition | Owner, date |
|---|---|---|---|
| R1 | No service until C02 and C04 are in | Countersign and sync-conflict queue in the release before go-live, tested in the ITHC's Route C scenario | Delivery manager, before go-live |
| R1 | Accept C05 short for one quarter | Supervisors check a weekly paper sample of safety-critical sign-offs until the in-app review exists | Head of fleet maintenance, end of Q1 |
| R2 | Accept C08 and C10 short, with a date | Standing admin accounts removed and log feed live, both written into the next contract change | Commercial lead and DTSL, three months |
| R3 | Go live without the Doris write path | SPANNER reads stock from a nightly export until C11 and C12 are in; no live connection to Doris | SRO, review at the next quarterly |

The R3 decision is the interesting one. Three controls short on a risk that can put an attacker on the MOD network, with a target of 4. The SRO didn't accept that risk; they removed the route. A nightly export is clunkier, and it means no live reservations for a few months, but nothing can walk down a cable that isn't plugged in. Sometimes the best control is not doing the risky thing yet.

What the SRO didn't get: a spider diagram, or an average. The average control score is about 1.5, which describes no risk in particular and would have prompted no decision at all.

## The CAAT view: what to score, and against what

CAAT asks for scores against CSF outcomes, not against your controls. Several SPANNER controls point at the same outcome, so the lens rolls them up: the target is the highest target among them, and the score is the *lowest* score among them. Weakest link, not average (Chapter 8, rule 3).

<!-- begin: caat -->
| Outcome | Target (set by) | Due by service | Score (weakest control) | Status | Risks | Book tests | Related CAF v3.1 |
|---|---|---|---|---|---|---|---|
| DE.CM-01 | 4 (R3) | 2 | 1 (C15) | Short now | R3 | T4.07 | C1, C2.b |
| DE.CM-03 | 3 (R1) | 2 | 0 (C05) | Short now | R1 | **none** | - |
| DE.CM-06 | 3 (R2) | 2 | 0 (C10) | Short now | R2 | **none** | C1 |
| DE.CM-09 | 4 (R3) | 2 | 0 (C19) | Short now | R3, R4 | T4.07, T7.08 | - |
| GV.SC-05 | 3 (R2) | 2 | 2 (C06) | On track | R2, R5 | T5.02 | A4.a |
| GV.SC-07 | 3 (R5) | 2 | 2 (C22) | On track | R5 | T4.02, T4.10, T5.04, T5.05 | A4.a |
| ID.AM-07 | 2 (R4) | 2 | 1 (C16) | Short now | R4 | T1.07 | A3.a, B3.a |
| PR.AA-01 | 4 (R3) | 2 | 2 (C01) | On track | R1, R3 | T4.03 | B2, B2.c, B2.d |
| PR.AA-03 | 3 (R1) | 2 | 2 (C01) | On track | R1, R2 | T4.03 | B2.b, B2.d |
| PR.AA-05 | 4 (R3) | 2 | 1 (C02) | Short now | R1, R2, R3, R4 | T4.03 | B2, B2.c |
| PR.DS-01 | 3 (R1) | 2 | 1 (C04) | Short now | R1, R4, R6 | T4.04 | B3, B3.c, B3.d |
| PR.DS-11 | 3 (R2) | 2 | 2 (C09) | On track | R2 | T4.08, T6.06 | B5.c |
| PR.IR-01 | 4 (R3) | 2 | 1 (C11) | Short now | R3 | T4.06 | - |
| PR.PS-01 | 2 (R6) | 2 | 3 (C23) | At target | R6 | T4.05 | B4, B4.b |
| PR.PS-02 | 3 (R5) | 2 | 2 (C21) | On track | R5 | T7.04 | B4 |
| PR.PS-04 | 3 (R1) | 2 | 0 (C10) | Short now | R1, R2 | T4.07 | B4 |
| PR.PS-06 | 3 (R5) | 2 | 2 (C20) | On track | R5 | T4.09 | B4, B4.b |
| RC.RP-03 | 3 (R2) | 2 | 2 (C09) | On track | R2 | T6.06 | - |

18 outcomes to score: 9 short now, 8 on track, 1 at target. 2 have no book test: DE.CM-03, DE.CM-06.
<!-- end: caat -->

How the DTSL uses it:

**Score only what's here, properly.** Eighteen outcomes out of 106. The rest are either inherited from the organisation (most of Govern), not relevant to SPANNER, or covered by the process tests every capability answers (context, risk method, threat model). Record which is which once, using Lens 3 in [Appendix B](appendix-b-lenses.md), and stop rescoring them every quarter.

**Watch the weakest link do its job.** PR.DS-01 (data at rest) has five controls behind it. Four are at 2 or 3. One, C04, the sync-conflict queue, is at 1. An average would call PR.DS-01 a comfortable 2. The weakest link calls it a 1, and names C04 and R1. That's the right answer, because a silently overwritten maintenance record is exactly the thing R1 is about.

**Write a test where the book has none.** Two outcomes have no book test. That's not the book being lazy (well, not only); they're specific to how SPANNER works. So the DTSL writes two local tests in the same shape as Appendix A:

| Local test | Outcome | Good enough |
|---|---|---|
| Supervisors review a weekly sample of safety-critical sign-offs against time, place and equipment, and record what they found | DE.CM-03 | A dated record each week, and exceptions followed up with the engineer |
| MOD receives the supplier's admin activity log, and a named person reviews it | DE.CM-06 | Feed live, reviewer named, at least one test alert seen and acted on |

Add them to your copy of `data/evidence-tests.csv` and the lens picks them up next time. One list, still.

**If your CAAT tool averages**, put the weakest-link score next to it in your report. The tool's number goes in the tool. This table goes to the SRO.

## The supplier view: what Sprocket can reuse

Sprocket already holds evidence for their 05-138 Level 2 controls, because their contract demands it. The supplier view lines each supplier or shared SPANNER control up with the 05-138 controls at that level that point at the same CSF outcome. MOD-only controls are left out: Sprocket has nothing to send for those.

<!-- begin: supplier -->
| Control | Who | Outcomes | Status at L2 | 05-138 controls to ask about |
|---|---|---|---|---|
| C01 Individual sign-in and re-authentication at sign-off | Shared | PR.AA-01, PR.AA-03 | Linked: start from their 05-138 evidence | 2200 Identity and access control, 2202 Device management, 2203 Privileged user management, 2208 Identity and Access Management (IdAM), 2217 Service accounts, 2218 System users and processes, 2702 Joiners, movers and leavers |
| C03 Append-only record history | Supplier | PR.DS-01, PR.PS-04 | Linked: start from their 05-138 evidence | 2308 Stored data, 2309 Mobile data, 2400 System security |
| C04 Sync conflicts queued for review, never silently resolved | Supplier | PR.DS-01 | Linked: start from their 05-138 evidence | 2308 Stored data, 2309 Mobile data |
| C07 Phishing-resistant MFA for supplier admins | Supplier | PR.AA-03 | Linked: start from their 05-138 evidence | 2202 Device management, 2208 Identity and Access Management (IdAM) |
| C08 Just-in-time admin access approved by MOD | Shared | PR.AA-05 | Linked: start from their 05-138 evidence | 2200 Identity and access control, 2203 Privileged user management, 2205 Least privilege, 2206 Least privilege - audit system, 2207 Separation of duties, 2216 Privilege failure handling, 2422 Physical and logical access restrictions |
| C09 Immutable backups in a separate account, restore tested | Supplier | PR.DS-11, RC.RP-03 | Linked: start from their 05-138 evidence | 2505 Resilient backups |
| C10 MOD visibility of supplier admin activity | Shared | DE.CM-06, PR.PS-04 | Linked: start from their 05-138 evidence | 2400 System security, 3100 Security monitoring, 3101 Monitor security controls |
| C11 Brokered interface allowing only named calls to Doris | Shared | PR.IR-01 | No link at this level: specify it in the contract | - |
| C13 Connector credentials in a credential vault, rotated | Supplier | PR.AA-01 | Linked: start from their 05-138 evidence | 2200 Identity and access control, 2203 Privileged user management, 2208 Identity and Access Management (IdAM), 2217 Service accounts, 2218 System users and processes, 2702 Joiners, movers and leavers |
| C15 Connector activity monitored | Shared | DE.CM-01, DE.CM-09 | Linked: start from their 05-138 evidence | 3100 Security monitoring, 3101 Monitor security controls, 3202 Proactive attack discovery, 3204 Presence of unauthorised system components |
| C17 Role-based access by fleet | Supplier | PR.AA-05 | Linked: start from their 05-138 evidence | 2200 Identity and access control, 2203 Privileged user management, 2205 Least privilege, 2206 Least privilege - audit system, 2207 Separation of duties, 2216 Privilege failure handling, 2422 Physical and logical access restrictions |
| C18 Exports limited to what the dashboard needs | Supplier | PR.DS-01 | Linked: start from their 05-138 evidence | 2308 Stored data, 2309 Mobile data |
| C19 Bulk-read alerts | Supplier | DE.CM-09 | Linked: start from their 05-138 evidence | 3101 Monitor security controls |
| C20 Secure development requirements in the contract, including a software bill of materials | Shared | GV.SC-05, PR.PS-06 | Linked: start from their 05-138 evidence | 1400 Supply chain, 2400 System security, 2401 Secure configuration |
| C21 Signed builds checked before MOD's tablet management will deploy them | Shared | PR.PS-02 | Linked: start from their 05-138 evidence | 2400 System security, 2426 Anti-malware capabilities |
| C24 Offline cache limited to the engineer's own jobs and a few days | Supplier | PR.DS-01 | Linked: start from their 05-138 evidence | 2308 Stored data, 2309 Mobile data |

15 of 16 supplier or shared controls link to at least one 05-138 control at L2. 1 don't.
<!-- end: supplier -->

Fifteen out of sixteen linked looks like a triumph. Read it carefully, because this is where lenses can fool you.

**Linked means "start here", not "done".** The link exists because both point at the same CSF outcome, and CSF outcomes are broad. Sprocket's evidence for 05-138 control 2308, Stored data, will show how they protect stored data across their business. It will not show that SPANNER queues sync conflicts instead of silently overwriting them. C04 is a SPANNER design decision, and only SPANNER evidence (a test record from this system) can show it works.

So the DTSL splits the ask in two, as Chapter 5 does:

| Kind of evidence | Example | Asked for |
|---|---|---|
| Organisational: true across Sprocket's whole business | Their 05-138 evidence for 2203 Privileged user management, behind C07 and C08 | Once per contract, reused across every MOD capability they support (test T5.04) |
| Capability: true of SPANNER specifically | C04's test record; C08's switch-off of standing admin accounts | For each control, from this system (test T5.05) |

Roughly: where the SPANNER control is a general good practice (C07, C09, C13), the 05-138 evidence does most of the work. Where it's something SPANNER does differently (C03, C04, C11, C24), the 05-138 link only tells you which conversation to have.

**No link means "write it down".** C11, the brokered interface to Doris, has no 05-138 control at Level 2. That doesn't make it optional; R3 is the highest-target risk on the register. It means nothing in Sprocket's existing obligations covers it, so it has to go into the contract in plain words with a measurable definition of done (test T5.02). "Only these six named calls, nothing else, tested at the ITHC" is measurable. "Secure integration with legacy systems" is not.

## What about CAF and 800-53?

**CAF is in.** The last column of the CAAT view shows the NCSC CAF v3.1 IDs related to each outcome, so if your organisation also reports against CAF, you know which conversation the evidence belongs in. The link is borrowed, not invented: MOD's published mapping ties 05-138 controls to both CSF and CAF, and the lens joins the two. That makes it a signpost. It says "this evidence is relevant to B3.c", not "B3.c is achieved", and a dash means only that MOD's mapping offers no route.

Mind the version. MOD mapped CAF v3.1, and NCSC has since moved to v4.0, where some IDs changed meaning. [Appendix B](appendix-b-lenses.md#caf-v31-by-way-of-05-138) has the warnings and the full list.

**NIST SP 800-53 isn't in**, so this page doesn't pretend otherwise. A made-up mapping is worse than none, because someone will eventually rely on it.

Adding another framework is one more column in the data, not another spreadsheet. The lens doesn't care which framework a column belongs to. If you're on an older CAAT question set keyed to CSF 1.1, the book's tests already carry CSF 1.1 IDs: Lens 1 in [Appendix B](appendix-b-lenses.md) gives you that view.

## Round again next quarter

The point of a script, rather than a heroic afternoon in Excel, is that it costs nothing to run again. Next quarter the DTSL changes some scores, updates the evidence column, perhaps adds a risk, and reruns it. The quarterly review stops being "refresh the spreadsheet" and becomes "what changed, and does anyone need to decide anything?"

```mermaid
flowchart LR
    RR[Risk register<br/>and control list] --> LN{{Run the lens}}
    LN --> SRO[SRO decides<br/>on what's short]
    SRO --> FIX[Fix, test,<br/>record evidence]
    FIX --> ITHC[Threat-led ITHC<br/>routes A, B, C]
    ITHC --> SC[Update scores<br/>and evidence]
    SC --> RR
    CH[Change or new threat] --> RR
```

The ITHC findings from worked example 1's three routes go straight into this loop ([worked example 4](worked-example-remediation.md) does it for real, notionally speaking): each finding traces to a risk, changes a score, and shows up in the SRO view the next time it's run. Closed loop, no remediation spreadsheet orbiting on its own.

## Good enough check

- Every control traces to a risk, and the script refuses to run if one doesn't: yes.
- Every score has evidence a stranger could check, written next to it: yes, in the evidence column.
- Targets come from risk, with the risk that set each one shown: yes, in the CAAT view.
- The SRO got decisions to make, not a spider diagram: yes, four, with owners and dates.
- The supplier got a short list of what to send, split into organisational and capability evidence: yes.
- Gaps in the book's own tests were noticed and filled locally: yes, DE.CM-03 and DE.CM-06.

## Get the files

The inputs: [spanner-risks.csv](../files/examples/spanner-risks.csv) and [spanner-controls.csv](../files/examples/spanner-controls.csv). Copy them, rename them, and fill them in for your own capability.

The outputs: [spanner-sro-view.csv](../files/lens-output/spanner-sro-view.csv), [spanner-caat-view.csv](../files/lens-output/spanner-caat-view.csv) and [spanner-supplier-view.csv](../files/lens-output/spanner-supplier-view.csv).

The script: [lens_capability.py](../files/lens/lens_capability.py). It needs `sbd_data.py` and the book's data folder beside it, so the [zip](../files/sbd-minus-smoke-and-mirrors-files.zip) is the easiest way to run it. More in [Get the files](../get-the-files.md).

The three tables above are rebuilt by `python lens/build_all.py`, so if the data changes, the page keeps up. The words around them aren't, so if the numbers shift a lot, reread the prose.
