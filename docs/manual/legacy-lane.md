> **Unofficial. Not MOD or NCSC endorsed.** All examples are notional. Any resemblance to a real programme would be deeply alarming.

# The legacy lane, or what to do with things that are already here

Secure by Design is about building security in from the start. Lovely. But most of Defence was started some time ago. There are systems in service that were accredited under the old regime, systems that were never formally accredited at all, and systems that have been "about to be replaced" since before some of their operators were born.

MOD has asked delivery teams and the front line commands to bring these into Secure by Design. The obvious question is how. You can't design security into something that was designed twenty years ago. And if nobody tells you what to do instead, the path of least resistance is to fill in the new forms with the old answers, call it onboarded, and move on. That is a compliance exercise, and it tells the SRO nothing.

This chapter is the other path. In one sentence: **for a legacy system, Secure by Design runs in reverse.** You recover the security assumptions the system was built on, test them against the system as it actually runs today, and make honest, time-limited risk decisions that fit how long the thing has left to live.

## What the policy says

Not much, and that's worth saying plainly. At the time of writing, the public guidance tells you *that* legacy capabilities must come into Secure by Design, but not *how*.

| Source | What it says about legacy | What it doesn't say |
|---|---|---|
| MOD Secure by Design guidance, *Who needs to do this* | If your capability has an existing security accreditation, you need to move to Secure by Design before it expires | How to do it, or what's different from a new capability |
| MOD guidance, *Capability registration* | Capabilities already registered on DART (the old assurance tool) are migrated to CAAT automatically | Migrating the record isn't the same as assessing the risk |
| MOD guidance, *CAAT maturity assessments* | In-service capabilities use the In-Service question set, based on NIST CSF. Not every CSF control is needed, depending on the risk assessment | How to score controls a legacy system can't meet |
| Dstl, *Secure by Design Problem Book* (GOV.UK) | Names technical debt in legacy platforms, capabilities in service for decades, and design assumptions forgotten over time as open problems | It's a call for research, not an answer |
| Cabinet Office, *Legacy IT Risk Assessment Framework* (GOV.UK) | A cross-government method for scoring how "legacy" an asset is: seven likelihood criteria and six impact criteria | It measures technical health, not security design, and it isn't an SbD method |
| NIST SP 800-37 Rev 2, section 2.2 | Organisations can enter the Risk Management Framework at whichever step suits the current state of the system | It's generic, and American |

The Australian Signals Directorate's practitioner guidance, *Managing the risks of legacy ICT*, and NCSC's guidance on obsolete products are the most practical public material on what to actually *do* to an old system. Both are good on containment. Neither knows anything about CAAT.

If MOD or CyDR publish specific legacy guidance, it wins. Check before you rely on this chapter, and tell me so I can update it.

## Think of it like this

When you build a new house, you choose where the doors go. When you buy an old one, you get a survey.

The surveyor doesn't redesign the house. They read what the seller told you, then go and look. The seller said it was rewired in 2005; the surveyor finds a fuse box from 1970. The seller said there's no damp; the surveyor finds a bucket in the loft. Each gap between what you were told and what's there becomes a decision: fix it, live with it for now, or walk away.

Legacy onboarding is a survey. The old accreditation is what the seller told you. Your job is to go and look.

## New and legacy are different jobs

| | New capability | Legacy capability |
|---|---|---|
| Controls | Choices you make | Mostly facts you inherit |
| Best evidence | Design intent, then test results | What the system actually does today |
| Treatment options | Design it in | Fix, contain, accept until a date, or retire |
| How much effort | Proportionate to its whole life | Proportionate to the life it has left |
| Who knows how it works | The current supplier and design team | Possibly nobody, possibly "the last guy" |
| Where it joins the seven steps | Step 1 | A light step 1, then straight to step 3 |

That last row matters. A new capability walks the steps in order. A legacy capability already exists, so most of steps 2, 4 and 5 have already happened, for better or worse. Your effort goes into finding out what's really there (step 3) and keeping it honest from now on (step 7).

```mermaid
flowchart LR
    N([New capability]) --> S1
    L([Legacy capability]) --> T[Triage the estate]
    T --> S1L[1 Context, light:<br/>recover, don't rewrite]
    S1L --> AS[Mine the old<br/>accreditation for assumptions]
    AS --> S3[3 Risk management:<br/>test assumptions against reality]
    S1[1 Context] --> S2[2 Plan] --> S3
    S3 --> D{Decide per risk}
    D -->|Fix or contain| S4[4 Controls, then 6 Verify]
    D -->|Accept until a date| S7
    D -->|Retire| R([Retirement plan])
    S4 --> S7[7 Through-life]
```

## What you actually do

### 0. Triage the estate

If your command has forty legacy systems, don't onboard forty at once. You'll produce forty thin assessments and no decisions. Put them in an order.

A simple triage needs four questions per system:

1. **How much would it hurt?** If it stopped, lied or leaked, what happens to the mission?
2. **How exposed is it?** Is it connected to anything, and to what?
3. **How sick is it?** Unsupported software, expired support contract, nobody who understands it. The Cabinet Office Legacy IT framework's likelihood criteria are a ready-made, defensible checklist for this.
4. **How long has it got?** The planned out-of-service date (OSD), and how much you believe it.

High harm, high exposure and a long remaining life go first. A system that's isolated, low-impact and retiring in nine months may only need a one-page risk acceptance and a retirement plan. That's not cutting corners. That's proportion.

### 1. Recover the context, don't rewrite it

You still need the Chapter 1 basics: purpose, boundary, data, people, interdependencies, risk appetite. But you're recovering them, not designing them. Start from whatever exists (the old accreditation pack, design documents, the support contract) and correct it against reality.

Two fields matter more for legacy than for new systems:

- **The OSD, with a confidence level.** "2029, funded" is very different from "2029, hoped".
- **Who actually knows how it works.** If the answer is one person nearing retirement, that's a risk in its own right. Write it down.

Draw the boundary *as it is*, not as it was accredited. Systems accrete. The diagram from the old accreditation is a starting point, not evidence.

### 2. Mine the old accreditation for assumptions

This is the step that makes legacy onboarding worth doing.

Every accredited system rests on assumptions, stated or not. "The network is isolated." "All users hold the right clearance." "The vendor supplies security patches quarterly." "Removable media is controlled by procedure." At the time, the accreditor accepted the risk *because* those things were true.

Go through the old accreditation, risk register and operating procedures, and pull out every assumption that a control or a risk decision depended on. Put them in a short table. That's your **assumption register**. Each assumption is a hypothesis, not a fact.

If there was never an accreditation, ask the people who run it what they believe keeps it safe. Their answers are the assumptions.

### 3. Test the assumptions against the running system

Now go and look. Prefer evidence from the system itself over evidence from documents:

| Assumption type | Good evidence | Weak evidence |
|---|---|---|
| "It's isolated" | Network discovery, firewall rules, a check for modems, wireless and maintenance links | The 2012 network diagram |
| "Users are controlled" | Current account list compared against the current staff list | The joiners and leavers procedure |
| "It's patched" | Installed versions compared against the vendor's support status | "Supplier maintains it" |
| "Media is controlled" | Port and device control settings; a walk round the room | The security operating procedures |
| "Somebody would notice" | Where the logs go, and whether anyone reads them | "Logging enabled" |

Each assumption ends up in one of three states: **holds**, **broken**, or **can't tell**. Broken and can't-tell both become entries in the risk register, written in the Chapter 3 format: cause, actor, event, impact, owner.

This is also where a vulnerability scan or a targeted ITHC earns its money. Scope it from the assumptions most likely to be wrong and most damaging if they are, not from a template.

### 4. Decide, per risk, with a date

New systems mostly *treat* risks by designing controls. Legacy systems have four realistic options:

| Option | What it means | When it fits |
|---|---|---|
| Fix | Change the system: patch, upgrade, reconfigure, remove a link | The fix is affordable and the system has enough life left to justify it |
| Contain | Leave the system alone and wrap it: segment it, restrict who can reach it, monitor it closely, switch it on only when needed | The system can't be changed but its surroundings can. This is the legacy workhorse |
| Accept until a date | The SRO accepts the risk explicitly, with an expiry date tied to the OSD or to a funded fix | The residual risk is within appetite for a known, limited period |
| Retire | Bring the OSD forward, or switch off the part that causes the risk | The risk is outside appetite and nothing affordable brings it back in |

The important word in that table is *date*. Open-ended acceptance of legacy risk is how systems end up "temporarily" exposed for fifteen years. Every acceptance gets an expiry, and when it expires the decision comes back to the SRO. If the OSD slips, the acceptance doesn't silently slip with it.

### 5. Score CAAT honestly, against risk-based targets

The In-Service CAAT question set will ask about controls your legacy system can't meet. Patch management on an unsupported operating system is the classic.

Don't inflate the score to make the spider diagram look healthy. A low score on a control, backed by a contained risk and a dated acceptance, is an honest and defensible answer. A "3" with no evidence on a system the vendor abandoned in 2015 is neither.

Set targets by risk and remaining life. A system leaving service in eighteen months doesn't need to climb two maturity levels; it needs its top risks contained and someone watching it. A system with fifteen years left does need a plan to improve, and that plan belongs in the capability's budget, not in a spreadsheet comment.

### 6. Keep it honest through life

Legacy systems age faster than new ones, in security terms. Step 7 for a legacy system should add three triggers to the normal review cycle:

- An acceptance reaching its expiry date
- A change in the OSD, in either direction
- A support milestone: vendor end of support, loss of a key person, a support contract ending

Any one of those means the risk decision is reopened, not just the score refreshed.

## What you produce

| Artefact | What it is | Feeds |
|---|---|---|
| Triage list | Every legacy system in the command, with harm, exposure, health and OSD, in onboarding order | Planning, funding bids |
| Recovered context statement | The Chapter 1 statement, written from reality, with OSD and confidence | Everything below |
| Assumption register | Each inherited assumption, its source, how it was tested and the result | Risk register, ITHC scope |
| Risk register | Broken and untested assumptions as risks, each with a decision and a date | CAAT, SRO decisions, step 7 reviews |
| Dated risk acceptances | What the SRO accepted, until when, and on what condition | Step 7 triggers |
| Retirement plan, if needed | How the system leaves service securely, including its data | Decommissioning |

Notice what isn't on the list: a back-filled design document for a design you can't change. Draw the system as it is. Don't write fiction about how it was meant to be.

## Good enough looks like

| Field | Good enough | Not yet |
|---|---|---|
| OSD | A date, whether it's funded, and who owns it | "Under review" |
| Boundary | An as-is diagram, dated, checked against discovery | The accreditation-era diagram, reissued |
| Assumptions | Ten to twenty, each tested, each marked holds, broken or can't tell | None listed, or all marked "holds" without evidence |
| Risk decisions | Every broken assumption has a decision, an owner and a date | "Legacy system, risk accepted" |
| CAAT | Scores that match the evidence, with targets set by risk and remaining life | A uniform 3 |
| Knowledge | How the system works is written down well enough that its expert could go on leave | "Ask Dave" |

## The trap

The commonest trap is **paper onboarding**. The old accreditation pack is relabelled, the risk register is copied across with the dates changed, CAAT is filled in to match, and the system is declared onboarded. Every assumption the old accreditation rested on is carried forward untested, now with a Secure by Design label on it. It looks complete and it's less true than before, because now everyone believes it's been checked.

The test that keeps you off that path is simple: **every onboarding activity must change a decision or a risk.** If an activity only produces a document, and that document doesn't change what anyone knows or does, stop doing it.

The second trap is the opposite: treating a legacy system like a new one, demanding the full set of step 4 and step 5 artefacts for a design that's twenty years old and a supplier that no longer exists. That burns effort on paperwork that can't change anything, and leaves no budget for the containment that would.

## For suppliers

If you support a legacy system, you probably know which of the old assumptions are no longer true. Say so early. It's far better for the delivery team to hear "that modem was fitted in 2011 and nobody told the accreditor" from you than from a tester.

Check what your contract actually obliges you to do. Older support contracts often predate current security conditions, and onboarding may ask for evidence the contract never priced. Raise that as a commercial question rather than quietly absorbing it or quietly not doing it.

If the original supplier has gone, the delivery team owns the knowledge gap. That belongs on the risk register too.

## A note on frameworks

Nothing here needs a different framework. Under NIST CSF 2.0, legacy issues concentrate in ID.AM-08 (assets managed throughout their life cycle), PR.PS-02 and PR.PS-03 (software and hardware maintained, replaced and removed according to risk), PR.IR-01 (networks protected from unauthorised logical access) and DE.CM-01 (networks monitored). Containment usually leans on the last two to make up for the first three. The lens scripts will show the CSF 1.1 and Def Stan 05-138 equivalents.

## Trebuchet corner

> **Notional example.** The Mk1 trebuchet is entirely fictional, as are its history, dates, supplier and risks. Nothing here describes any real system.

Remember the old wooden trebuchet the crews fall back on in Chapter 1, the one that frightens the horses? That's the Mk1. Despite the timber, it has a steam winding engine and a fire-control computer, it entered service in 1998, and it was accredited under the old regime. Its accreditation expires next year. The new trebuchet should replace it in 2029, so the Mk1 has three years left, funded, though everyone has a cousin who remembers the last time a replacement was "definitely" on time.

The busy colonel, now SRO for both, asks the DTSL to bring the Mk1 into Secure by Design without spending more on it than it's worth.

**Triage.** High harm (it still fires real payloads), moderate exposure, poor health (the fire-control computer's supplier closed in 2015), three years left. It goes near the top of the list, but with a containment budget, not an upgrade budget.

**Assumption register.**

| Assumption from the old accreditation | Tested by | Result | Becomes |
|---|---|---|---|
| Fire-control computer has no external connections | Physical inspection and discovery scan | Broken: a dial-up maintenance modem was fitted in 2011 for remote diagnostics, and is still plugged in | Risk L1 |
| Only trained crew can operate the fire-control computer | Account list against crew roster | Broken: twelve accounts, four belonging to people who left; one shared "BOILER" account | Risk L2 |
| Supplier provides security patches | Vendor support status | Broken: supplier closed in 2015, no patches since | Risk L3 |
| Firing tables are loaded from controlled media only | Port settings and a walk round the workshop | Holds: ports are disabled, media is logged | None |
| Someone reviews the fire-control logs | Ask who; find the logs | Can't tell: logs exist on the machine, nobody has looked at them since 2019 | Folded into L1 and L2 |

**Decisions.**

| Risk | Decision | Detail | Until |
|---|---|---|---|
| L1, maintenance modem allows remote access | Retire the link | Modem removed. Diagnostics done on site. Cost: one screwdriver | Closed |
| L2, stale and shared accounts | Fix | Leavers removed, shared account replaced with named accounts, monthly account check added to the crew's routine | Closed, check monthly |
| L3, unpatched fire-control computer | Contain, then accept until a date | With the modem gone it has no connections. Logs collected weekly to a separate machine and reviewed. Residual risk within appetite while isolation holds | Accepted to the OSD, 2029, or any new connection, whichever is sooner |

**CAAT.** Patch management scores 1, honestly, with the containment and dated acceptance as evidence. The target for that control is also 1, because no amount of effort will make an orphaned computer patchable in three years, and the colonel has accepted that in writing. Access control moves from 1 to 2 with the monthly check as evidence. The spider diagram has a dent in it. The dent is true, and the colonel can explain it in one sentence.

Three weeks of effort, one screwdriver, and the SRO now knows the real position of a system that had been "accredited" for twenty-five years. That's onboarding. The relabelled pack would have taken longer and told the colonel nothing.

## Legacy lane checkpoint

- Is the system on a triage list, with an OSD you believe?
- Is there an as-is boundary, checked against the running system?
- Has every inherited assumption been tested and marked holds, broken or can't tell?
- Does every broken assumption have a decision, an owner and a date?
- Do the CAAT scores match the evidence, with targets set by remaining life?
- Will an expiring acceptance or a slipping OSD trigger a review automatically?

If yes, the system isn't just onboarded. It's understood, which is better.

## Sources

- MOD, *Secure by Design: who needs to do this*, digital.mod.uk
- MOD, *Secure by Design: capability registration*, digital.mod.uk
- MOD, *Secure by Design: CAAT maturity assessments*, digital.mod.uk
- Dstl, *Secure by Design Problem Book*, GOV.UK, first published April 2025
- Cabinet Office, *Guidance on the Legacy IT Risk Assessment Framework*, GOV.UK, updated August 2026
- NIST SP 800-37 Rev 2, *Risk Management Framework for Information Systems and Organizations*, section 2.2
- Australian Signals Directorate, *Managing the risks of legacy ICT: practitioner guidance*, cyber.gov.au
- NCSC, *Obsolete products*, device security guidance, ncsc.gov.uk
