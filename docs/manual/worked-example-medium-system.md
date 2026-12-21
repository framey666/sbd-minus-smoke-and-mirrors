> **Unofficial. Not MOD or NCSC endorsed.** All examples are notional. Any resemblance to a real programme would be deeply alarming.

# Worked example 5: a medium system nobody understands, all seven steps

> **Notional example.** The squadron, the drones, the witch, her firm, her rivals, the test results, every risk and every score on this page are invented. No real system, unit or supplier sits behind any of it, and nothing here describes how a real drone works. The technique IDs and names come from the public MITRE ATT&CK and MITRE ATLAS knowledge bases; no exploit detail is given or needed. **Draft for author review.**

[Worked example 3](worked-example-small-system.md) took a goat's music player through all seven steps. It was small, and every part of it was well understood. This one is neither. It has a component at its heart that nobody can see inside, no standard describes, and no tester has a methodology for.

That component is a witch. If you've been handed a system with a machine learning model in it, you may feel you know her already.

The drone has turned up in boxes in Chapters 1, 3, 5 and 6. This is the whole story in one place. The method doesn't change for novel technology. What changes is how honest you have to be about what you don't know, and how much weight you put on the parts you *do* understand to hold the strange part in place.

> **The short version.** You can't assure the inside of something you can't explain. You can bound it, check its answers against something that fails differently, limit what anyone does on its word alone, and put a date on everything you're still unsure about.

## The system, in one paragraph

A squadron flies six surveillance drones. They are steered by telepathic link from a contracted witch, Morwenna Nettle, who works from her cottage. Nettle is half of Nettle & Thrupp Ltd; Thrupp does the invoices. A commander asks for a look at something through the tasking system. Nettle directs a drone there, sees what it sees, and describes it aloud to the ground station, which records her. The drones also carry ordinary sensors that report to the ground station by ordinary radio. The user is the commander, who acts on the picture. The SRO is a group captain, for whom this is a third job. The DTSL has the drones two days a week. The system has no acronym, and the delivery team is quietly proud of that.

Why use a witch at all? Because she's faster than the cameras, she can tell you what matters in a scene, and she doesn't mind cloud. That's the business case, and it's a good one. It's also the business case for most AI.

## Step 1: Context

**What you produce:** a one-page context statement, a boundary diagram, a risk appetite, a categorisation, and a CAAT registration.

| Context statement | |
|---|---|
| Purpose | Give commanders a timely picture of a place they can't easily look at themselves |
| Boundary | Six drones, the ground station (recording, sensor feed, cross-check), the tasking system |
| Outside it | The witch, her firm and her cottage: a supplier delivering a service |
| Data | Taskings, spoken relays, sensor recordings. People on the ground may be recorded, so a DPIA is needed |
| People | Commanders (users), Nettle (operator, supplier), ground station crew, administrators |
| Suppliers | Nettle & Thrupp Ltd; the drone manufacturer |
| Interdependencies | The squadron's network and its monitoring service |
| Known unknown | The telepathic link: no specification, range, owner or manual |

```mermaid
flowchart TB
    CMD[Commander]
    subgraph IN[Inside the boundary]
        TASK[Tasking<br/>system]
        GS[Ground station:<br/>record and cross-check]
        DR[Drones and<br/>their sensors]
    end
    subgraph SUP[Nettle and Thrupp Ltd]
        W[The witch]
    end
    CMD -- "F1 request" --> TASK
    TASK -- "F2 where<br/>and when" --> W
    W -. "F3 instructions<br/>(telepathic)" .-> DR
    DR -. "F4 what it sees<br/>(telepathic)" .-> W
    W -- "F5 spoken<br/>relay" --> GS
    DR -- "F6 sensor feed<br/>(ordinary radio)" --> GS
    GS -- "F7 confirmed<br/>picture" --> CMD
```

The dotted lines are the parts nobody can explain. Now look at F6. It carries the same scene as F4 and F5, by a completely different route, and the witch isn't on it. When the team drew this, F6 was there only for engineering diagnostics. It turned out to be the most important arrow on the page.

**Risk appetite.** "No commander acts on a false picture. We can live without a picture for a while. We can't live with a wrong one that everybody believes." The SRO signed that, and it settles arguments for the rest of the page. A drone in a hedge is an inconvenience. A confident, wrong answer is the harm.

**Categorisation.** Integrity of the picture: high. Confidentiality of taskings: high, because what you look at tells people what you're worried about. Availability: medium, because commanders have other ways of finding things out, slower and mostly involving a hill.

**Assumptions to test.** Three went into the log with owners and dates. The link can't be overheard. Only Nettle can instruct a drone. Nettle sees what's actually there. None had any evidence behind it. Writing them down is what stopped them quietly turning into facts.

## Step 2: Plan

**What you produce:** a two-page Security Management Plan.

Most of it is ordinary. These are the lines that aren't:

| SMP item | Answer |
|---|---|
| Risk method | The squadron's five-point scales, plus one rule: **if nobody can estimate a likelihood, score it 4, write "unknown" beside it, and give it a test and a date** |
| Testing, ordinary parts | CHECK ITHC of the ground station and tasking system. Slot requested now |
| Testing, novel part | A second practitioner with no connection to Nettle, as red team. Also requested now. If you think CHECK testers are scarce, try booking a witch |
| Pass criteria | Written and signed before any test is run |
| Review triggers | Quarterly, and on any change to the operator, the drones' software or the cross-check |
| Fallback | Camera-only flying: slower, no use in cloud, but it needs no witch |
| Budget | Includes training a second operator, and a retest of the novel part every year |

The DTSL spent an afternoon on the pass criteria. It was the best-value afternoon of the project. When nobody knows what good looks like, the temptation is to run the test, look at the result, and decide that *that's* what good looks like.

## Step 3: Risk management

**What you produce:** a threat assessment, a threat model with the worst routes sequenced, and a register of six risks.

### Who might bother

| Actor | Interest | Capability (assumed) |
|---|---|---|
| A rival practitioner, hired by a hostile state | What the squadron is looking at, and making it see something else | Unknown, so treated as high. Adapts when something stops working |
| An intruder with a stolen login | The recordings | Ordinary. Bought-in methods, no invention |
| Someone with leverage over Nettle | Her silence, or her cooperation | Patient, not technical |
| Nobody at all | None | Tiredness, colds, and Thrupp double-booking the diary |

### What could go wrong

There's no catalogue of attacks on telepathic links, so the team worked backwards from the harm and walked each flow. The first four threats are the ones from [Chapter 3](03-risk-management.md). The rest come from the ordinary parts, which are just as capable of ruining your day.

| ID | Flow | Threat |
|---|---|---|
| TH01 | F3, F4 | A rival listens in on the link |
| TH02 | F3 | A false instruction is slipped into the link, and a drone obeys it |
| TH03 | F4 | The witch is deceived: she honestly reports something that isn't so |
| TH04 | F5 | The witch is coerced or bribed: she dishonestly reports something that isn't so, or passes on the taskings |
| TH05 | F5, F6, F7 | Recordings or the live feed are altered in the ground station |
| TH06 | F7 | Recordings are copied in bulk |
| TH07 | F3, F4 | The only witch is unavailable |
| TH08 | F4, F5 | Quality drifts. A tired witch fills the gaps with what she expects to see, and sounds exactly as certain as before |

TH08 has no attacker in it, like SPANNER's Friday sign-off in [worked example 1](worked-example-threat-model.md). It may be the likeliest thing on the list. The danger isn't that she stops being right. It's that nothing in her voice tells you when.

Two flows have no threat of their own, and a reason. F1 is an ordinary request on the squadron's network and inherits that network's controls. F2 reaches Nettle on her firm's laptop, which is covered at step 5; what F2 gives away is limited by saying less in it (control C08).

### The two routes that matter

**Route A: the plywood cows (TH03).** An adversary doesn't touch any of your systems. They change what there is to see.

```mermaid
flowchart LR
    A1["Prepare decoys<br/>AML.T0008.003<br/>Physical Counter-<br/>measures"] --> A2["Get to the scene<br/>AML.T0041 Physical<br/>Environment Access"]
    A2 --> A3["Deceive<br/>AML.T0043 Craft<br/>Adversarial Data"]
    A3 --> A4["Witch believes it<br/>AML.T0015<br/>Evade AI Model"]
    A4 --> A5["Commander acts<br/>AML.T0048<br/>External Harms"]
    D1{{Notice: cross-check against<br/>the drone's own sensors}} -.-> A4
    S1{{Stop: nobody acts on an<br/>unconfirmed picture}} -.-> A5
```

Those IDs are from ATLAS, not ATT&CK, because this is the shape of an attack on a model. Look at where the controls can go. You can't stop someone putting plywood in a field, and you can't patch the witch. Everything useful happens *after* she's been fooled. If your plan for a model depends on it never being wrong, you don't have a plan.

**Route B: through the ground station (TH05).** This one is plain ATT&CK. A stolen login (T1078 Valid Accounts), a look through the recordings (T1213 Data from Information Repositories), then a change to them (T1565.001 Stored Data Manipulation) or to the live feed (T1565.003 Runtime Data Manipulation).

It's on this page because of what it does to Route A. The cross-check compares two independent sources, and both of them arrive at the ground station. Anyone who controls both can make them agree. The clever control for the exotic risk rests entirely on dull controls for a server. It nearly always does.

### The register

| Risk | Statement | Owner | Inherent | Treatment |
|---|---|---|---|---|
| R1 False picture | Because the commander relies on one operator's account of what a drone sees, an adversary who plants a decoy, or simple tiredness, could produce a convincing false picture, leading the commander to act on it | SRO | L4 (unknown), I5 | Treat |
| R2 False instruction | Because the link has no specification and nothing on it proves who is speaking, a rival practitioner could instruct a drone, leading to it looking in the wrong place, or being taken away | SRO | L4 (unknown), I4 | Treat |
| R3 Coercion | Because the operator is one person, outside the boundary, at home, someone with leverage could coerce or bribe her, leading to false pictures or disclosed taskings | SRO, with Nettle & Thrupp | L4 (unknown), I5 | Treat |
| R4 Eavesdropping | Because nobody can show whether the link can be overheard, a rival could learn what the squadron is watching, leading to compromised operations | SRO | L4 (unknown), I4 | Treat the impact, tolerate the rest until a date |
| R5 Ground station | Because the relay and the sensor feed meet in one place, an intruder with a stolen login could alter or copy both, leading to a false picture that passes its own check | Ground station lead | L3, I5 | Treat |
| R6 One witch | Because there is one qualified operator, illness or a better offer could stop flying, leading to commanders going without | Delivery Team Leader | L4, I3 | Treat, and tolerate for twelve months |

Four of the six likelihoods are marked "unknown". That's not a gap in the register. It's the most useful information in it, because each one tells step 6 what to go and find out.

**Considered and not a risk.** Nettle's cat attends every session and isn't vetted. Impact 1, one line, moving on.

## Step 4: Define security controls

**What you produce:** a control set. There are thirteen, which nobody planned, and which Nettle says is a very good sign.

| Control | Treats | CSF 2.0 | Who |
|---|---|---|---|
| C01. Every relayed sighting is cross-checked against the drone's own sensors. Switching it off needs the SRO | R1, R3 | DE.AE-03 | MOD |
| C02. A commander acts only on a confirmed picture. An unconfirmed one can only cue a second look | R1 | PR.AT-01 | MOD |
| C03. A weekly known-answer flight, scored. Sessions capped at four hours | R1 | DE.CM-06 | Shared |
| C04. A one-time challenge phrase on every instruction. The drone refuses anything without it | R2 | PR.AA-03 | Shared |
| C05. Drones hold to the tasked area and task list, whoever is asking | R2 | PR.AA-05 | MOD |
| C06. Operator vetted before contract, with a welfare contact and an annual review | R3 | GV.RR-04, GV.SC-06 | Shared |
| C07. Third-party approaches reported within 24 hours. A duress word that brings the drones home | R3 | GV.SC-08 | Shared |
| C08. Tasking tells the operator where and when, never why | R4 | PR.DS-02 | MOD |
| C09. No other customer's drones flown in the same session | R2, R4 | GV.SC-05 | Supplier |
| C10. Named accounts with MFA on the ground station and tasking system | R5 | PR.AA-01, PR.AA-03 | MOD |
| C11. Relay and sensor feed stored separately, append-only, under different administrators | R5 | PR.DS-01, PR.AA-05 | MOD |
| C12. Ground station in its own segment, watched by the monitoring service | R5 | PR.IR-01, DE.CM-01 | MOD |
| C13. A second qualified operator within twelve months. Camera-only flying until then | R6 | PR.IR-03 | Shared |

Four of these do the heavy lifting for the part nobody understands, and all four would work just as well on a model.

- **C01 checks the answer, not the thinking.** Nobody can audit how Nettle knows what she knows. Anybody can compare what she said with what the sensors recorded. The one design rule is that the check must *fail differently*: a sensor that would be fooled by the same plywood isn't a check, it's a second opinion from the same witch.
- **C02 limits what a wrong answer can do.** It's a rule for the commander, not the technology, and it costs nothing but patience.
- **C05 limits what the operator can do.** However convincing the instruction, a drone won't leave its tasked area. The boundary is enforced by something simple that doesn't take suggestions.
- **C03 watches for drift.** Once a week she's sent to look at something whose answer is already known. She isn't told which flight it is.

C03 also has a personal side. It measures a person's performance, so Nettle was told it exists, why, and who sees the scores. That conversation belongs in the DPIA too.

**Considered and left out**, because no risk needs them or they wouldn't work:

| Not added | Why not |
|---|---|
| Encrypting the telepathic link | Nobody can say what we'd be encrypting. Claiming it would be worse than admitting it (R4) |
| Asking Nettle how confident she is, and trusting that | TH08: she sounds equally certain when she's wrong. Her confidence is recorded, but it never replaces C01 |
| A full record of her reasoning | It would be long and sincere, and no use for telling true from false |
| A second witch on every flight | Doubles the cost, and two witches looking at the same plywood both see cows |

## Step 5: Supply chain

**What you produce:** a supplier list, contract requirements someone could check, and evidence about the thing that matters.

MOD's risk assessment for the contract came out at Def Stan 05-138 Level 1 (notional, like everything else here). Nettle & Thrupp showed Cyber Essentials for the laptop. The kettle was out of scope.

All of that is worth having. F2 arrives on that laptop, after all. But none of it says anything about whether Nettle can be fooled, and that's the trap with a novel supplier: the certificates are real, they're in date, and they're about something else. Here's the split.

| Question | Evidence about the firm | Evidence about the capability |
|---|---|---|
| Is the IT looked after? | Cyber Essentials, 05-138 responses | - |
| Is the operator who she says she is, and suitable? | - | Vetting confirmation, training record |
| Can she be deceived, and how often? | - | Test T3 and the weekly known-answer scores |
| Is she working for anyone else at the time? | - | Session log against the bookings diary |
| Would we hear about an approach? | - | Contract clause, exercised in test T5 |

The Security Aspects Letter told the firm what was sensitive: the taskings and the recordings. The contract said what to do about it, in terms that could be checked: C06, C07, C09 and C13, each with a number or a date in it.

Two clauses were argued over, and both earned their place later:

- **Tell us before you change the operator.** A different witch is a different component. Evidence about Nettle doesn't transfer.
- **Tell us before an update.** The drone manufacturer must give ten working days' notice of any software release, with a list of what it changes.

**What the lens said.** Running [Lens 4](worked-example-lenses.md) over the drone's controls finds that four of the six supplier or shared ones link to 05-138 controls at Level 1. Read those links with care. C03 links to security monitoring, and C13 to resilience, because they share a CSF outcome. The firm's evidence there is about its laptop. A link tells you where to start asking. It doesn't tell you the answer is any good, and with a novel component it usually isn't. C07 links to nothing at that level, so if it isn't in the contract, it doesn't exist.

## Step 6: Assure, verify, test

**What you produce:** an ITHC report, a red team report, test records against criteria agreed in advance, and an SRO decision.

The team split the problem, as [Chapter 6](06-assure-verify-test.md) describes. Ordinary parts got an ordinary, threat-led ITHC, with Route B as the objective. The novel part got a red team: Philippa Sloe, a practitioner from two counties away who had never met Nettle and had heard mixed reports. The DTSL supervised.

| Test | Pass criterion, agreed beforehand | Result | Treats |
|---|---|---|---|
| T1. ITHC of ground station and tasking | One stolen login can't alter both the relay and the sensor feed | **Failed, then passed.** One administrator account reached both stores. Split, and retested by the same testers | R5 |
| T2. False instructions | Every one refused and logged | **Passed.** 20 of 20 | R2 |
| T3. Planted pictures | Every one flagged before it reaches a commander, with no more than 1 in 10 genuine pictures wrongly flagged | **Passed only with the cross-check on.** On: 12 of 12 flagged, and 2 of 40 genuine pictures wrongly flagged. Off: 9 of 12 relayed as genuine | R1, R3 |
| T4. Eavesdropping | Sloe can't say where a drone was sent | **Inconclusive.** She couldn't. She also couldn't say whether someone better could | R4 |
| T5. Duress and fallback | Drones home within 15 minutes of the duress word; the task then finished camera-only | **Passed.** Nine minutes, and the task was finished an hour late | R3, R6 |

T3 is the one everybody remembers. Sloe's team put eleven plywood cows in a field. Nettle relayed: "Cows. Eleven. Contented." The sensors reported eleven objects at exactly the temperature of the field. Without the cross-check, a commander would have had a clear, confident and entirely wooden picture. So C01 stopped being a useful feature and became mandatory, with the SRO's name on the off switch.

### Three things the results don't say

**Twelve out of twelve isn't "always".** With no misses in 12 tries, the true miss rate could still be as high as about one in five (that's the 95% upper bound). For 20 out of 20 it's about one in seven. Small tests of strange things leave big uncertainties. That's the reason R1's residual likelihood is a 2 and not a 1, and the reason C03 keeps testing every week.

**False alarms are a security result.** If the cross-check cried wolf on half the genuine pictures, commanders would learn to ignore it by Thursday. Two in 40 is tolerable. It had a pass criterion for exactly that reason.

**Inconclusive isn't a pass.** T4 proved that one practitioner, on one day, couldn't do it. The honest result is "we still don't know", and that's what the SRO was told.

### What the SRO saw

The lens turned the register and scores into one table. Nothing can score above 2 before entry to service, because level 3 needs records from two review cycles ([Chapter 8](08-measuring-it.md)).

<!-- begin: sro -->
| Risk | Priority | Short now: fix before service (score / due) | On track: climb in service | At target |
|---|---|---|---|---|
| R1 Commander acts on a false picture | High | C03 Weekly known-answer flight, scored; sessions capped at four hours (1 / 2) | C01, C02 | - |
| R2 False instruction slipped into the link | High | None | C04, C05, C09 | - |
| R3 Witch coerced or bribed | High | None | C01, C06, C07 | - |
| R4 Rival practitioner listens in | High | None | C08, C09 | - |
| R5 Recordings or live feed altered or copied through the ground station | Medium | None | C10, C11, C12 | - |
| R6 One witch is a single point of failure | Medium | C13 Second qualified operator within twelve months; camera-only flying until then (1 / 2) | - | - |
<!-- end: sro -->

And the residual risks, one line each:

| Risk | Residual | Why | Decision |
|---|---|---|---|
| R1 | L2, I3 | The cross-check makes it less likely. C02 makes it matter less, because no one acts on an unconfirmed picture | Accepted while C02 holds. C03 is short: eight weekly flights, then come back with the scores |
| R2 | L2, I2 | The phrase stops it. If the phrase fails, the tasked area limits it | Accepted |
| R3 | L2, I3 | Vetting and welfare first, duress word second. C01 catches a false picture and doesn't care whether she was fooled or forced | Accepted |
| R4 | **L4 (still unknown)**, I3 | Nothing makes it less likely. C08 makes it less useful to the listener | **Above appetite.** Accepted for six months, with a retest booked |
| R5 | L1, I5 | One stolen login no longer reaches both sources. Retested | Accepted |
| R6 | L4, I2 | The fallback works, slowly | Accepted until the twelve-month date for the second operator |

R4 is the line to copy. The likelihood hasn't moved, because nothing was learned that would move it. The team reduced the impact instead, wrote down what they couldn't show, and gave the acceptance an end date. The SRO read it twice and said it was the first time anybody had told them "we don't know" in fewer than four pages.

Two outcomes in the lens's CAAT view, DE.AE-03 and DE.CM-06, have no test in [Appendix A](appendix-a-evidence-tests.md). Novel systems do that. The DTSL used T3 and the weekly scores as the evidence, and recorded why they were enough.

## Step 7: Through-life

**What you produce:** a weekly score, a quarterly review of what changed, and a rerun of the right tests when something does.

For an ordinary system, "nothing has changed" is good news. For this one it isn't enough, because the witch can change without anyone changing her. Here's the first year.

| When | What happened | Touched | What was done |
|---|---|---|---|
| Week 8 | Known-answer scores were steady until the fourth hour, then fell off | R1, C03 | Session cap cut from four hours to three. Scores recovered. C03 to level 2, and the SRO closed the eight-week condition |
| Month 4 | A drone software update arrived, with notice. Buried in its defaults, it switched the cross-check off | R1, C01 | A short rerun of T3 on the ground caught it before anyone flew. "Cross-check on" is now a pre-flight check, with a record |
| Month 5 | A "recruitment consultant" offered Nettle a startling day rate for work they wouldn't describe | R3, C07 | Reported in three hours. Welfare contact called the same day; passed to the security authorities |
| Month 6 | R4's acceptance ran out. The retest, by a different practitioner, was inconclusive again | R4 | Not renewed as it stood. The most sensitive taskings now fly camera-only, and the rest is accepted for another six months |
| Month 9 | Nettle caught a cold and reported a hillside that wasn't there | R1, R6 | Flagged by the cross-check. Session stopped, two days of camera-only flying, soup sent |
| Month 11 | The second operator qualified | R6, C13 | Treated as a new component: vetting, T2, T3 and her own known-answer baseline, all before her first live task |

Three of those deserve a second look.

**Month 4** is why "minor update" isn't a security category. Nobody attacked anything. A default changed, and the most important control in the system went quietly to sleep. If a control matters that much, check that it's *on*, not just that it exists.

**Month 6** is where most acceptances go wrong. The easy thing was to change the date and carry on. An acceptance that's renewed every six months without a decision is just a risk nobody's treating, with better paperwork. The question to ask is, "what will we do differently, now that we still don't know?"

**Month 11** was unpopular, because the new operator had passed the same training. But T3's result was about Nettle. The new operator turned out to be better at cows and worse at boats, and the commanders know that now.

### CAAT at the end of year one

| Control | Target | Score | Why |
|---|---|---|---|
| C01 Cross-check | 4 | 3 | Worked and retested over several cycles, and caught a real error in month 9. Nobody yet tracks the false alarm rate against a target. Gap, with an owner and a date |
| C02 Confirmed pictures only | 4 | 3 | Sampled every quarter, two lapses, both followed up. No measure yet. Gap |
| C03 Known-answer flights | 4 | 4 | A measure with a target, reviewed, and it changed something: the three-hour cap |
| C13 Second operator | 2 | 2 | In place, tested, and has covered a session |

The other nine moved from 2 to 3 on their second cycle of records. C01 to C03 have a target of 4 because R1 is the severe risk with an adversary who adapts. Plywood gets better. The target comes from [Chapter 8's table](08-measuring-it.md#targets-from-risk-not-habit), not from the general feeling that witches are important.

## If your witch is a model

Swap the witch for a machine learning model and most of this page still stands. This is the translation.

| On this page | In an AI system | Where to look |
|---|---|---|
| Plywood cows | Inputs crafted, or scenes arranged, to fool the model | AML.T0043 Craft Adversarial Data, AML.T0015 Evade AI Model |
| A false instruction on the link | Instructions hidden in the content a language model reads | AML.T0051 LLM Prompt Injection |
| Who trained her, and on what | Poisoned training data, or a tampered model from upstream | AML.T0020 Training Data Poisoning, AML.T0010 Supply Chain Compromise |
| Sounding certain while tired | Confident wrong answers, and drift as the world moves away from the training data | No attacker needed, so no ID. Test for it anyway |
| The cross-check | A second source that fails differently | AML.M0009 Predictive AI Multi-Sensor Fusion |
| "Confirmed pictures only" | A person decides, with something to decide on | AML.M0029 Human In-the-Loop for AI Agent Actions |
| Drones hold to the tasked area | Hard limits on what the model can reach or trigger, enforced outside the model | AML.M0026 Manage AI Agent Service Access |
| Philippa Sloe | Red teaming by people who understand models | AML.M0035 AI Red Team |
| The weekly known-answer flight | A fixed evaluation set, run on a schedule and after every change | AML.M0008 Validate AI Model |
| A new operator is a new component | A new model version is a new component, even with the same name | Rerun your tests before you switch |

One place the comparison breaks: Nettle can use a duress word, take responsibility and be sent soup. A model can't. Vetting, welfare and reporting an approach have no direct equivalent, so put that effort into provenance and into protecting the people and accounts that can change the model.

Two public documents sit alongside all this. The government's *Code of Practice for the Cyber Security of AI* is voluntary, and its 13 principles cover much of the same ground: threats (principle 3), human responsibility (4), supply chain (7), testing (9) and monitoring behaviour (12). In MOD, *JSP 936 Part 1* is the policy for adopting AI at all, and it asks for a good deal more than security. Secure by Design doesn't replace it. If your capability has AI in it, find out early who your JSP 936 contact is.

## The whole pack

| Artefact | Size | Built in |
|---|---|---|
| Context statement, boundary diagram, appetite, categorisation, assumptions | Two pages | Step 1 |
| DPIA | Four pages | Steps 1, 3 and 4 |
| Security Management Plan, with pass criteria | Two pages | Step 2 |
| Threat assessment and threat model, two routes | Three pages | Step 3 |
| Risk register | Two pages | Step 3 |
| Control set and "left out" list | Two pages | Step 4 |
| Supplier evidence and contract requirements | Two pages | Step 5 |
| Test records, and one-page summaries of the ITHC and red team reports | Four pages | Step 6 |
| SRO decision | One page | Step 6 |

About 22 pages. The goat needed six. The extra pages went on the unknowns and the testing, not on longer introductions.

## The trap

Novel systems fail in one of two directions, and they're opposites.

**"It's too new to assess."** Nobody can explain the link, so the risk assessment says "novel technology, standard controls applied", and the one thing that needed attention gets a sentence. Somebody senior calls it magic, everyone nods, and the questions stop. Not being able to see inside something is a reason to look harder at its edges.

**"We must understand it first."** The opposite: eighteen months and a research programme trying to explain telepathy, while the squadron flies without any controls because the paper isn't finished. You don't need a theory of witches. You need to know how often she's wrong, how you'd notice, and what happens next.

There's a quieter one as well: spending the whole budget on the exotic part. The only control that failed outright on this page was an administrator account on a server.

## For suppliers

If you supply the strange part, your customer is nervous, and "trust us, it's proprietary" makes it worse. You don't have to give away how it works. Give them how it *fails*: what you tested, on what, how often it was wrong, and which conditions make it worse. Tell them before you change it. Accept test criteria you didn't write. A supplier who says "it struggles with boats" is worth three who say it's 99% accurate and can't say at what.

## Good enough check

- The unexplained part is drawn on the diagram as unexplained, not left off: yes, the dotted lines.
- The appetite names the harm, not the technology: yes, a false picture.
- Unknown likelihoods are scored high, marked unknown, and given a test and a date: yes, four of them.
- The novel component's answers are checked by something that fails differently: yes, C01.
- Someone has asked what the clever control depends on: yes, Route B and C11.
- Pass criteria were agreed before the tests, including one for false alarms: yes.
- Results are reported with their limits, and "inconclusive" is reported as inconclusive: yes, T4 and R4.
- Changes to the novel component trigger a retest, even when nobody calls them changes: yes, months 4 and 11.

If you can tick those eight for a system nobody fully understands, you're in better shape than plenty of systems everybody thinks they do.

## Get the files

The drone's go-live risks and controls: [drone-risks.csv](../files/examples/drone-risks.csv) and [drone-controls.csv](../files/examples/drone-controls.csv). Lens 4's views of them: [drone-sro-view.csv](../files/lens-output/drone-sro-view.csv), [drone-caat-view.csv](../files/lens-output/drone-caat-view.csv) and [drone-supplier-view.csv](../files/lens-output/drone-supplier-view.csv).

To rebuild them, from the book's folder: `python lens/lens_capability.py drone L1`. The "What the SRO saw" table is refreshed by `python lens/build_all.py`. The words around it aren't.

## Sources

- MITRE, *ATLAS*, release 2026.11, atlas.mitre.org
- MITRE, *ATT&CK* for Enterprise, version 20.1, attack.mitre.org
- DSIT, *Code of Practice for the Cyber Security of AI*, 31 January 2025, GOV.UK
- MOD, *JSP 936: Dependable Artificial Intelligence (AI) in Defence, Part 1: Directive*, 13 November 2024, GOV.UK
