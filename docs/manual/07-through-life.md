> **Unofficial. Not MOD or NCSC endorsed.** All examples are notional. Any resemblance to a real programme would be deeply alarming.

# Chapter 7: Through-life, or the long bit nobody budgets for

Congratulations, the capability is in service. The delivery team has moved on to the next thing, the champagne has been drunk, and the trebuchet has flung its first payload with commendable accuracy.

Now it has to stay secure for twenty years.

This is the step where the old accreditation model quietly fell apart. In my experience, periodic re-accreditation tended to turn into a last-minute document refresh. Designs went stale. Risk was rarely measured in any real sense. By the time anyone looked properly, the system on the floor bore only a passing resemblance to the system on paper. Secure by Design will go the same way unless step 7 is done properly, and done properly mostly means done simply, so that it actually happens.

Everything in the previous six chapters was set up to make this one easier. The risk register is live, the controls have owners and evidence, the tests are automated where possible, and the through-life cost line exists. This chapter is about using all of that, rather than letting it rot.

## What the policy says

ISN 2023/09 covers step 7 in paragraphs 44 to 46, with some earlier paragraphs that only bite now.

| ISN 2023/09 | What it asks for | Who |
|---|---|---|
| Para 44 | "Security does not stop once the capability is deployed." Keep assessing security performance and fix vulnerabilities quickly | All |
| Para 45 | Take a whole-life approach to security using the Defence Lines of Development, build a culture of learning from experience, and show you're actively improving | SRO |
| Para 46 | Continuously reassess risks against functional changes, vulnerabilities and threats, and set up a mechanism to maintain the security posture | Capability Owner and Delivery Team Leader, for the SRO |
| Para 22 | Hand the security approach over to the Capability Owner before service | Delivery Team Leader |
| Para 27d | Identify the risks that transfer into service | Delivery Team Leader |
| Para 29 | Review cyber risk at a frequency that suits the risks, at least quarterly | DTSL |

On top of that, every capability on the central CAAT register is reviewed at least quarterly.

The matching Cabinet Office principles are 9 (*embed continuous assurance*), 10 (*make changes securely*) and 5 (*build in detect and respond*). In NIST RMF terms, this is the Monitor step, and the loop back to the start whenever something changes.

## Think of it like this

You've bought a car. The annual MOT matters, but nobody thinks it *is* car maintenance. Maintenance is the oil change, the tyres, the warning light you don't ignore, the recall letter you act on, and the service book that shows it was all done.

And when you sell it, the service history goes with it. A car with a full service history is worth more than one with a shrug and "it's been fine".

Through-life security is the servicing, not the MOT. The quarterly review is the MOT. The service history is the risk register and its evidence.

## What you actually do

```mermaid
flowchart TB
    subgraph OPS[Operations and SOC]
        A1[Monitor, detect,<br/>respond]
        A2[Patch and manage<br/>vulnerabilities]
    end
    subgraph CO[Capability Owner and in-service DTSL]
        B1[Take the handover]
        B2[Security check<br/>on every change]
        B3[Review: what changed?]
        B4[Measure and report]
    end
    subgraph SUP[Supplier]
        C1[In-service support,<br/>notify changes]
    end
    subgraph SRO[SRO]
        D1[Decide on anything<br/>outside appetite]
    end
    B1 --> A1
    B1 --> A2
    A1 --> B3
    A2 --> B3
    C1 --> B2
    B2 --> B3
    B3 --> B4 --> D1
    B2 -. significant change .-> S2([Back to step 2])
    D1 --> B3
```

### Step by step

**1. Take the handover properly.** Para 22 says the security approach transfers to the Capability Owner before service. In practice this is where knowledge falls through the floor. The handover shouldn't be a spreadsheet of document names with a Y/N column. It should be the SMP, the risk register with the risks that transfer into service flagged (para 27d), the control set with owners, the test history, the open acceptances with their dates, and a conversation. A half-day walkthrough beats a hundred-page pack.

The test is the one from Chapter 1: could the new owner explain the capability's security position back to you without phoning the delivery team? If not, the handover isn't finished.

**2. Run detect and respond.** The logging, monitoring and alerting designed in Chapter 4 only count if someone watches them. Confirm who receives alerts, how fast they respond, and when that was last exercised. An incident response plan that has never been rehearsed is a document, not a capability.

**3. Manage vulnerabilities.** Keep an accurate list of the components the capability is built from, including software versions and firmware, so you can tell quickly whether a newly published vulnerability affects you. Patch within the times you agreed in the contract (Chapter 5). Triage new vulnerabilities against the risk register, as in Chapter 6: a vulnerability on your most serious attack route matters more than its score suggests. Where you can't patch, contain, and record the decision with a date.

**Rehearse the bad day.** When the next Log4Shell lands, someone will ask "are we exposed?" within the hour. Decide now who owns that question, which searches they run against the component list, how quickly suppliers must answer (put a time in the contract, as in Chapter 5; 24 hours is a reasonable start), which stopgaps are pre-approved, and when the SRO hears. Treat "don't know" as "yes" until shown otherwise. Once a year, replay a real past vulnerability as a tabletop and time it. Teams that were slow during Log4Shell were mostly slow because nobody owned the question, not because the data didn't exist.

**4. Check every change.** Principle 10 says make changes securely. Every change gets a security impact check, proportionate to its size. Most take five minutes: does this change the boundary, the data, the suppliers, the attack routes or a control? If no, record that and carry on. If yes, it's a significant change, and it re-enters the seven steps at step 2, as the flow diagram in the introduction shows. A new cloud region, a new supplier, a new interface or a new data type is significant. A font change on the crew display is not.

**5. Review what changed, not what exists.** In service, the quarterly review is the main thing standing between you and the accreditation failure mode. There's a full thirty-minute script [below](#the-quarterly-review-that-isnt-lip-service); here's the short version. Ask the five "what changed?" questions from Chapter 3, plus one that matters more in service: has any risk acceptance reached its expiry date?

If every answer is no, the review takes ten minutes, and that's a success, not a failure. Record that you asked. If any answer is yes, rescore the affected risks and take anything outside appetite to the SRO.

Reviews should also be triggered by events, not just the calendar: a significant change, a serious vulnerability in a component you use, an incident anywhere similar, an acceptance reaching its expiry date, or a change in the out-of-service date.

**6. Keep the evidence fresh.** Evidence ages. A test result from three years ago says little about today. Automate what you can (configuration checks, vulnerability scans, control tests from Chapter 6) so that evidence refreshes itself. Re-scope the periodic ITHC from the *current* threat model and register, not from last year's scope.

> **Automate, or fall behind.** The people probing your attack surface automated years ago. Internet-wide scanners find newly exposed services within hours, exploit code follows disclosure ever faster, and attackers are increasingly using machine learning and AI to find gaps and chain them together. They don't wait for your quarterly review. A defence that depends on someone remembering to run a check will always be a step behind, and if it's difficult, it won't get done.
>
> So automate everything that doesn't need a human judgement:
>
> - **Knowing what you have.** Component inventory and versions generated from the platform and the build pipeline, not typed into a spreadsheet.
> - **Knowing it's still configured right.** Drift checks against the agreed baseline, alerting when something changes.
> - **Knowing what's vulnerable.** Scans matched against the inventory, so a new advisory tells you where you're affected rather than starting a hunt.
> - **Knowing the controls still work.** Control tests from Chapter 6 running in the pipeline and on a schedule, each result stamped with its date.
> - **Knowing when to wake someone.** Thresholds tied to the risk register that trigger a review, not a calendar.
>
> What you can't automate is the judgement: whether a risk is tolerable, and who accepts it. That stays with people, and the SRO in particular. Automation's job is to get them the facts quickly, while those facts still matter.

**7. Measure a few things that matter.** The SRO needs to know whether security is holding up, without an average score or a spider diagram. A handful of measures, each tied to a risk or a control, is enough. See below.

**8. Think across the Lines of Development.** Para 45 asks for a whole-life approach using the DLOD. Security isn't just equipment. New crews need training on the security procedures (Training). Staff turnover loses knowledge (Personnel). Spares come through a supply chain (Logistics). Data flows to new places over time (Information). A short check across the lines at each annual review catches what a purely technical review misses.

**9. Learn and improve.** Para 45 also asks for a culture of learning and visible improvement. Every incident, near miss and test finding should leave the capability slightly better than before. Write down what you changed because of it.

**10. Plan the exit.** CADMID ends with D for disposal, and so does security. When the capability leaves service: MOD data returned or securely destroyed, with certificates from suppliers (Chapter 5); keys and certificates revoked; accounts closed; the risk register closed with a final note; and the lessons passed to whoever builds the replacement.

## The quarterly review that isn't lip service

Every capability on the central CAAT register gets reviewed at least every three months, and again after any significant change, new threat or breach. On paper that's exactly right. In practice, multiply it by a few hundred capabilities and a small central team, and something has to give. What usually gives is the review itself. It shrinks to a score check and a date change, because that's the only version that fits the time available.

Nobody designed it that way. The system counts reviews *done*, not decisions *made*, so a review that changed nothing looks exactly as good as one that caught a problem. People respond sensibly to what's counted.

The way out is to stop reviewing the capability and start reviewing the *change*. The register, the controls and the scores were all agreed last time. The only questions worth thirty minutes of anyone's quarter are: what's different now, which risks does it touch, and does anyone need to decide anything?

### The six inputs

The DTSL builds a short change pack before the meeting. If the automation described above is in place, most of it assembles itself. Each input has a job: it tells the review which risks to look at, and which to leave alone.

| Input | Where it comes from | What it changes in the review |
|---|---|---|
| New or changed threats | Threat reporting, NCSC advisories, incidents at similar capabilities, new techniques against the attack routes in the threat model | Recheck the likelihood of the risks on those routes |
| Changes to the system | Change impact records since last time (point 4 above) | Confirm the significant ones went back to step 2; check nothing slipped through as "minor" |
| Findings | Vulnerability scans, ITHC, audits, supplier notifications | Trace each one to a risk; any that trace to none mean the threat model has a gap |
| Incidents and near misses | Your own SOC and service desk | Did the controls on that route work? A control that worked in anger is the best evidence you'll get |
| Stale evidence | Controls whose newest evidence is older than one review cycle | Under [rule 2 of the rubric](08-measuring-it.md#four-rules-that-stop-the-drift), anything at 3 or above drops a level until refreshed |
| Risks on the move | Acceptances reaching their expiry date, residual risk drifting towards the edge of appetite, out-of-service date changes, supplier changes | These are the SRO's decisions coming due. Get them on the table early |

If an input is empty, write "checked, nothing" against it and name the source. "Nothing changed" is an answer. "Nobody looked" isn't, and the record should make it obvious which one you've got.

### The thirty minutes

Chaired by the in-service DTSL. In the room (or on the call): the Capability Owner or their deputy, the supplier's service manager, and whoever runs operations or the SOC. The SRO doesn't usually attend. They get one page afterwards, and that page is the point of the meeting.

| Minutes | Item | The question | What comes out |
|---|---|---|---|
| 0 to 5 | Last time's actions | Closed, with evidence? Or just closed? | Actions closed or carried, with reasons |
| 5 to 15 | Walk the change pack | For each item: which risk does it touch? | A short list of affected risks. Everything else is untouched and stays that way |
| 15 to 22 | Rescore what moved | Using the [Chapter 8 rubric](08-measuring-it.md#the-rubric): what does the evidence say now? | Updated control scores and residual risks, for the affected risks only |
| 22 to 27 | The gap list | Which controls are below target, which risk does each touch, and is what's left inside appetite? | The gap list from the [SRO brief](08-measuring-it.md#what-to-ask-for), refreshed |
| 27 to 30 | Decide and escalate | Does anything need the SRO, or another capability's owner? | Escalations, actions with owners and dates, and any new triggers |

If the change pack is empty and no acceptance is due, skip to the last item. Ten minutes, recorded, done. That's a good review, not a lazy one.

Two health checks stop the short version becoming the only version. If a capability reports "nothing changed" four quarters running, suspect the inputs, not the capability: somebody has stopped feeding the change pack. And if the gap list never has anything on it, check the targets. Targets set [from risk](08-measuring-it.md#targets-from-risk-not-habit) usually leave a few honest gaps in a living system.

```mermaid
flowchart TB
    subgraph SRC[Sources, mostly automated]
        S1[Threat reporting<br/>and advisories]
        S2[Change impact<br/>records]
        S3[Scans, ITHC,<br/>supplier notices]
        S4[SOC incidents<br/>and near misses]
        S5[Evidence ages<br/>and expiry dates]
    end
    subgraph DTSL[In-service DTSL]
        P1[Build the<br/>change pack]
    end
    subgraph REV[Review meeting, 30 minutes]
        R1{Anything<br/>changed?}
        R2[Which risks<br/>does it touch?]
        R3[Rescore those<br/>risks only]
        R4[Refresh the<br/>gap list]
        R0[Record: checked,<br/>nothing changed]
    end
    subgraph SRO[SRO]
        D1{Outside<br/>appetite?}
        D2[Fund the fix,<br/>accept for a period,<br/>or change the use]
        D3[Endorse the<br/>CAAT update]
    end
    S1 --> P1
    S2 --> P1
    S3 --> P1
    S4 --> P1
    S5 --> P1
    P1 --> R1
    R1 -- no --> R0 --> D3
    R1 -- yes --> R2 --> R3 --> R4 --> D1
    D1 -- yes --> D2 --> D3
    D1 -- no --> D3
    R2 -. significant change .-> ST2([Back to step 2])
```

### What comes out

| Output | Goes to | Good enough |
|---|---|---|
| Review record | File, and the CAAT entry | Each input named, with "checked, nothing" or what was found |
| Updated risk register | Everyone who uses it | Only the affected risks touched, each with the reason |
| Gap list | SRO | One line per control below target: risk, residual, action, owner, date |
| SRO decision | Review record, CAAT, contract where needed | One of: endorse, fund the fix, accept for a stated period, or change how the capability is used |
| CAAT update | Central register | Scores that moved, and the evidence that moved them |

The CAAT update comes last on purpose. It's the output of the review, not the review.

### Events beat the calendar

The quarterly review is a safety net, not a schedule. Attackers don't wait for it, and a new exploit for a component on your most serious attack route doesn't become less urgent because the next review is in eleven weeks. So the rule is simple: **when a trigger fires, the review happens then.** The calendar only catches what no trigger caught.

| Event | How you hear about it | Review by | What the review asks |
|---|---|---|---|
| A vulnerability in a component you use is being exploited | NCSC alerts, supplier notices, the matching described under point 6 | Days for a component on an impact 5 attack route; within two weeks otherwise | Are we exposed? Which risk does it touch? Does the control on that route still hold? |
| A threat change on one of your attack routes | Threat reporting, the Cyber Security Assessor, incidents at similar capabilities | Within two weeks; now if it's being actively used (see escalation below) | Has the likelihood of the risks on that route changed? |
| An incident or near miss | Your own SOC and service desk | Within a week of closing it | Did the controls on that route work? What would have stopped it sooner? |
| A significant change | The change check under point 4 | Before it goes live | Back to step 2, at the right weight |
| A finding on a top risk | Scans, ITHC, audit | Within two weeks | Does the control still work as stated? Does the residual move? |
| A supplier change | Supplier notification, as the contract requires (Chapter 5) | Before the change takes effect, where the contract allows | Who now holds which controls, and on what evidence? |

The times are a starting point. Set your own in the SMP, from the impact of the risks each event can touch, the same way [Chapter 8 sets targets](08-measuring-it.md#targets-from-risk-not-habit).

A triggered review is small. It looks only at the risks the event touches, uses the same rubric, and gets recorded in the same format as the quarterly. If a triggered review lands within a few weeks of the quarterly and covers the whole change pack, it counts as that quarter's review. One that covers a single risk doesn't: the next quarterly still happens, and starts by checking the triggered review's actions.

Watch the ratio over a year. A capability with four calendar reviews and no triggered ones either lives a very quiet life or has triggers that aren't wired to anything. The [trebuchet's first year](#trebuchet-corner) had a triggered review in Q2, four hours after a chipset vulnerability was published, and a significant change in Q3. That's about right for something that's out in the world.

### When to escalate

Some things shouldn't wait for the next meeting, and some shouldn't stop at the DTSL. Write these into the SMP so nobody has to argue about them on the day.

| Trigger | Goes to | By when |
|---|---|---|
| A residual risk is now outside appetite | SRO | Before the CAAT update is endorsed |
| A risk acceptance expires within the next quarter | SRO | At this review, so there's time to fix or renew |
| A capable threat is actively using one of your attack routes | SRO, and operations | Now, out of cycle. Don't wait for the meeting |
| Evidence for a control on an impact 5 risk has been stale for two cycles | SRO | At this review. It's a quiet way of not knowing |
| The supplier has missed the agreed patch time twice | Commercial lead | At this review. That's a contract conversation |
| A significant change | Back to step 2 | Before the change goes live |
| A risk you hold lands on another capability | That capability's owner | At this review. Tell them; don't assume |

### SPANNER's first quarter in service

> **Notional example.** SPANNER, Sprocket & Daughters, Doris and everything that happened to them are fictional. The system, its risks R1 to R6 and controls C01 to C24 come from [worked example 1](worked-example-threat-model.md) and [worked example 2](worked-example-lenses.md); the go-live ITHC and its findings are in [worked example 4](worked-example-remediation.md).

At entry to service, SPANNER's SRO made four decisions, [recorded in worked example 2](worked-example-lenses.md#the-sro-view-what-youre-accepting). Three of them came due at the first quarterly review, which is exactly why they were dated. The DTSL's change pack:

| Input | What was in it | Risk touched |
|---|---|---|
| Threats | An advisory on criminal groups phishing IT suppliers' admins with repeated push prompts | R2 |
| Changes | Sprocket brought in a subcontractor for out-of-hours tablet support | R2, R5 |
| Findings | Nothing new from scans. The ITHC's Route C retest passed | R1 |
| Incidents | Two sync conflicts in the quarter. Both were queued for review, not silently resolved | R1 |
| Stale evidence | C23 (tablet encryption, inherited from MOD tablet management) scored 3 on a compliance report now five months old | R6 |
| Risks on the move | C05's paper-sample acceptance ends this quarter. C08 and C10's three-month acceptance ends this quarter. The R3 nightly-export decision was due for review | R1, R2, R3 |

The meeting took 28 minutes. What it found:

- **R1 got better.** The two queued sync conflicts are the first cycle of real-world records for C04, and the retest is evidence for C02. The in-app supervisor review (C05) shipped in month two, so the paper sample was stopped. C05 moved from 0 to 2. One more clean cycle and C04 can go to 3.
- **R6 dropped a level on paper.** C23's evidence was older than one cycle, so under rule 2 it fell from 3 to 2. The fix was one email to the tablet management service for its current report, which arrived the next day. Rule 4 (inherited controls carry their source's evidence) did the rest. No real risk change, but this is how stale evidence quietly piles up if nobody's counting.
- **R2 got worse.** The advisory raised the likelihood of the very attack R2 describes. C07 (phishing-resistant MFA) holds against push-prompt phishing, but the subcontractor's new admins had been set up with ordinary push prompts, so C07 dropped from 2 to 1 for part of the boundary. Standing admin accounts still existed (C08 at 1) and MOD still couldn't see admin activity (C10 at 0). The acceptance was about to expire. Residual risk: outside appetite. Escalated.
- **R3 held.** The brokered interface (C11) was built and tested, now at 2. The least-privilege account (C12) wasn't finished. The review recommended keeping the nightly export for another quarter.
- **The subcontractor** was checked as a change. New people with access to tablets, so it went back through step 2 at light weight: supplier assurance (C22) extended to cover them, and their admins added to the scope of C08.

The SRO's page had two lines on it. The decisions:

| Risk | Decision | Condition | Owner, date |
|---|---|---|---|
| R2 | Not accepted again. Fund the fix | Subcontractor admins moved to phishing-resistant MFA now; standing admin accounts removed within four weeks, paid for from the in-service budget; log feed (C10) in the next contract change, with a date | Commercial lead and DTSL, four weeks for C08, next contract change for C10 |
| R3 | Keep the nightly export one more quarter | No live write path to Doris until C12 is finished and tested | SRO, next quarterly |

Then the CAAT entry was updated: three scores moved (C05 and C11 up, C07 down), C23 dipped and recovered within the week, and each change came with the evidence behind it. The colonel noted that it was the first CAAT update they'd signed that came with reasons.

Not one minute was spent on R4, on R5's build pipeline controls, or on the controls nothing had touched. That's not cutting corners. That's where the corners weren't.

## Measures that mean something

Here's a starter set. Pick the few that matter for your capability, and set targets from the risk appetite, not from habit.

| Measure | What it tells the SRO | Ties to |
|---|---|---|
| Risks outside appetite, and how long each has been there | Whether the position is getting better or worse | Risk register |
| Acceptances expiring in the next quarter | Decisions coming their way | Dated acceptances |
| Critical patches applied within the agreed time | Whether vulnerability management is working | Contract requirement, Chapter 5 |
| Hours from a published vulnerability to a confident yes or no on exposure | Whether you can answer the question that matters on the bad day | Component list, supplier clause, drill |
| Controls with evidence less than one review cycle old | Whether the evidence is still true | Control set, CAAT |
| Time from test alert to a human responding | Whether detect and respond actually works | Detect controls |
| Findings closed with retest evidence | Whether fixes are real | Chapter 6 |
| Significant changes that went through a security check | Whether change control is working | Principle 10 |

Notice what isn't there: an average maturity score. Averages hide the weakest link, and the weakest link is where attackers go. Chapter 8 shows how to score maturity in a way that doesn't hide it.

## What you produce

| Artefact | What it is | Feeds |
|---|---|---|
| Handover record | What transferred, to whom, when, and the walkthrough notes | In-service ownership |
| Live risk register | Updated at every review and trigger, with acceptances dated | SRO decisions, CAAT, next ITHC |
| Change impact records | One line per change, with the significant ones flagged | Step 2 re-entry, audit |
| Vulnerability and patch records | What was found, what was done, how fast | Measures, risk register |
| Review records | What was asked, what changed, what was decided | CAAT quarterly review, audit |
| Measures | The handful above, against targets from the appetite | SRO, governance boards |
| Disposal record | Data return or destruction, revocations, final register note | Closure, successor capability |

## Good enough looks like

| Field | Good enough | Not yet |
|---|---|---|
| Handover | Walkthrough held; new owner can explain the position unaided | Document list with Y/N |
| Review | The "what changed?" questions asked and answered, decisions recorded | Date updated, nothing else |
| Triggers | Defined events that force a review, written in the SMP | Calendar only |
| Change | Every change checked; significant ones re-enter step 2 | Security consulted "where appropriate" |
| Evidence | Mostly automated, with age tracked | Last tested at acceptance |
| Measures | A few, tied to risks, with targets from the appetite | An average score |
| Disposal | Planned, with data and key handling covered | "Out of scope" |

## The trap

The quarterly ritual. Every capability on the register must be reviewed at least quarterly, and at scale that can turn into lip service: open the record, glance at the scores, change the date, move on. It feels like compliance. It's actually the accreditation failure mode, rebuilt with a new name.

The fix isn't more paperwork. It's making the review ask about change, making it short when nothing has changed, and making events, not just the calendar, trigger it. The [thirty-minute script](#the-quarterly-review-that-isnt-lip-service) above is one way to do that.

The second trap is evidence rot. The capability passed every test at acceptance. Five years later, nobody has tested anything since, the patching contract lapsed in year three, and the alerting goes to a mailbox nobody reads. Everything looks fine on paper, because the paper hasn't changed.

The third is the lost handover: the DTSL who knew everything leaves, and the next one inherits a folder and a phone number that no longer works.

## For suppliers

In-service support is where the contract from Chapter 5 earns its keep. Patch within the agreed times, and report against them. Tell the customer about changes before you make them: new subcontractors, new hosting, new locations. When you learn of a vulnerability in your product, tell them promptly, even if you haven't fixed it yet.

And keep your own evidence fresh. If your DCC certificate or other evidence is renewed, send the new one without being chased. Being the supplier who's easy to assure is a competitive advantage.

## A note on frameworks

Through-life work sits in NIST CSF's Detect, Respond and Recover functions, with improvement outcomes under Identify. CAF covers it across its objectives C and D (detecting cyber security events and minimising their impact). ISO/IEC 27001 puts continual improvement in clause 10. Different labels, same job: keep watching, keep fixing, keep improving.

## Trebuchet corner

> **Notional example.** The trebuchet, its first year in service and everything that happened in it are entirely fictional.

**Handover.** At acceptance, the delivery team handed the Capability Owner the SMP, the risk register (R1 to R5, with R1, R2 and R5 flagged as transferring into service), the control set with in-service owners, the test history, F3's dated acceptance, and a half-day walkthrough. The in-service DTSL explained the security position back to the colonel the following week. Handover complete.

**The first year.**

| Quarter | What happened | What changed |
|---|---|---|
| Q1 | Review asked the five questions. Nothing had changed | Ten minutes. Recorded. Done |
| Q2 | A vulnerability was published in the radio chipset used for the firing link | Exposure confirmed in four hours: the component list named the chipset, and the prime confirmed the affected firmware version the same afternoon. Triggered review of R1. The chipset flaw allowed denial of service but not message forgery, so C1 still held. Jamming was already tolerated with a manual fallback (Chapter 3). Patch scheduled in the next firmware release. No change to R1 |
| Q3 | The prime announced it was moving the update service to a different cloud provider | Significant change: re-entered step 2. The Chapter 4 Cloud Security Principles table was redone for the new provider and its evidence checked under Chapter 5 before the move was allowed |
| Q4 | F3's dated acceptance (old TLS on the update service web interface) reached its expiry | The move in Q3 had fixed it. Retest evidence obtained; acceptance closed |

**Measures at year end.** Risks outside appetite: none. Critical patches within 14 days: 100%. Controls with evidence younger than one quarter: 85%, because the solar controller check (C6) is only done at acceptance; it was added to the annual maintenance routine. Alert to human response: under five minutes in both exercises. One significant change, checked.

**Across the lines.** At the annual review, the Training line turned up something the technical review missed: two batteries of newly trained crews had never been shown what the C3 alert looks like. They were trained the following month.

**Annual ITHC.** Re-scoped from the updated register, with a new objective: try the move to the new cloud provider from an attacker's point of view. The colonel was pleased to see a scope that had changed since last year.

None of this was dramatic. That's the point. A through-life process that works is mostly short reviews, a few triggered ones, and the occasional significant change handled properly.

### The goat, briefly

> **Notional example.** Fictional gateway, fictional goat, fictional retirement.

The goat's gateway has a quarterly vulnerability scan, an annual certificate renewal with a named owner, and a change check whenever the streaming service changes its terms. In year two the goat retired to a farm. Its successor inherited the gateway and the brass band playlist. The access list was updated the same day, which is more than can be said for many human leavers.

## Legacy lane

> **Already in service?** For a legacy system, step 7 is where it lives from now on. Add three triggers to the normal review cycle: an acceptance reaching its expiry date, a change to the out-of-service date in either direction, and a support milestone such as the vendor ending support or a key person leaving. Any of them reopens the risk decision, not just the score. Plan the exit early: legacy systems often hold data nobody has catalogued, and disposal is where it leaks. See [The legacy lane](legacy-lane.md).

## Step 7 checkpoint

- Did the handover pass the "explain it back without phoning anyone" test?
- Does every review ask what changed, and record the answer?
- Are escalation triggers written into the SMP, so nobody argues about them on the day?
- Are review triggers defined, beyond the calendar, with a time to review for each, and do they take priority over the next scheduled review?
- Does every change get a security check, with significant changes going back to step 2?
- Is most evidence refreshed automatically, with its age tracked?
- Could you say "are we exposed?" within a day, and have you timed it?
- Does the SRO see a few meaningful measures rather than an average score?
- Is there a plan for disposal?

If yes, your capability is being kept secure, not just kept compliant. And when the next significant change comes along, you'll find yourself back at step 2, with everything you need already in place. That's the loop. That's Secure by Design.
