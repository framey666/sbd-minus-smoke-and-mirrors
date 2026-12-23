> **Unofficial. Not MOD or NCSC endorsed.** All examples are notional. Any resemblance to a real programme would be deeply alarming.

# Chapter 7: Through-life, or the long bit nobody budgets for

Congratulations, the capability is in service. The delivery team has moved on to the next thing, the champagne has been drunk, and the trebuchet has flung its first payload with commendable accuracy.

Now it has to stay secure for twenty years.

This is the step where the old accreditation model quietly fell apart. By the time anyone looked properly, the system on the floor bore only a passing resemblance to the system on paper. Secure by Design will go the same way unless step 7 is done properly, and done properly mostly means done simply, so that it actually happens.

Everything in the previous six chapters was set up to make this one easier: a live register, controls with owners and evidence, automated tests and a through-life cost line. This chapter is about using all of that, rather than letting it rot.

## What the policy says

ISN 2023/09 covers step 7 in paras 44 to 46, and puts it well: "Security does not stop once the capability is deployed." Keep reassessing risks as the system, its vulnerabilities and the threats change, fix problems quickly, and show you're improving. Some earlier paragraphs bite now too: the handover (para 22), the risks that transfer into service (para 27d) and the quarterly minimum for reviews (para 29). Every capability on the central CAAT register is also reviewed at least quarterly.

The full table is in [Appendix D](appendix-d-policy-notes.md#step-7-through-life).

## Think of it like this

You've bought a car. The annual MOT matters, but nobody thinks it *is* car maintenance. Maintenance is the oil change, the tyres, the warning light you don't ignore, the recall letter you act on, and the service book that shows it was all done.

And when you sell it, the service history goes with it. A car with a full service history is worth more than one with a shrug and "it's been fine".

Through-life security is the servicing, not the MOT. The quarterly review is the MOT. The service history is the risk register and its evidence.

## What you actually do

```mermaid
flowchart TB
    subgraph OPS[Run team, including the SOC]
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

That covers the knowledge. The people who'll run it day to day need more than that, and sooner: see [below](#a-handover-nobody-gets-ambushed-by).

**2. Run detect and respond.** The logging, monitoring and alerting designed in Chapter 4 only count if someone watches them. Confirm who receives alerts, how fast they respond, and when that was last exercised. An incident response plan that has never been rehearsed is a document, not a capability.

**3. Manage vulnerabilities.** Keep an accurate list of the components the capability is built from, including software versions and firmware, so you can tell quickly whether a newly published vulnerability affects you. Patch within the times you agreed in the contract (Chapter 5). Triage new vulnerabilities against the risk register, as in Chapter 6: a vulnerability on your most serious attack route matters more than its score suggests. Where you can't patch, contain, and record the decision with a date.

**Rehearse the bad day.** When the next Log4Shell lands, someone will ask "are we exposed?" within the hour. Decide now who owns that question, how quickly suppliers must answer (put a time in the contract; 24 hours is a reasonable start), which stopgaps are pre-approved, and when the SRO hears. Treat "don't know" as "yes" until shown otherwise. Once a year, replay a real past vulnerability as a tabletop and time it.

**4. Check every change.** Principle 10 says make changes securely. Every change gets a security impact check, proportionate to its size. Most take five minutes: does this change the boundary, the data, the suppliers, the attack routes or a control? If no, record that and carry on. If yes, it's a significant change, and it re-enters the seven steps at step 2, as the flow diagram in the introduction shows. A new cloud region, a new supplier, a new interface or a new data type is significant. A font change on the crew display is not.

Then ask one more question: **does this change what the people running it have to know or do?** A change can leave every risk where it was and still land a new console and a pile of out-of-date procedures on the support team. If the answer is yes, they agree the plan before it goes ahead.

**5. Review what changed, not what exists.** Ask the five "what changed?" questions from Chapter 3, plus one that matters more in service: has any risk acceptance reached its expiry date? If every answer is no, the review takes ten minutes, and that's a success, not a failure. There's more [below](#the-quarterly-review-that-isnt-lip-service).

**6. Keep the evidence fresh.** Evidence ages. A test result from three years ago says little about today. Automate what you can (configuration checks, vulnerability scans, control tests from Chapter 6) so that evidence refreshes itself. Re-scope the periodic ITHC from the *current* threat model and register, not from last year's scope.

> **Automate, or fall behind.** The people probing your attack surface automated years ago, and they don't wait for your quarterly review. [NCSC's 2025 AI assessment](https://www.ncsc.gov.uk/report/impact-ai-cyber-threat-now-2027) says the gap between a flaw being disclosed and being exploited is already down to days, and that AI will almost certainly shorten it. A defence that depends on someone remembering to run a check will always be a step behind. So automate everything that doesn't need a human judgement:
>
> - **What you have.** Component inventory and versions, generated rather than typed.
> - **Whether it's still configured right.** Drift checks against the agreed [platform baseline](04-define-controls.md#from-control-to-setting-three-layers).
> - **What's vulnerable.** Scans and advisories matched against the inventory.
> - **Whether the controls still work.** Control tests from Chapter 6, on a schedule, each result dated.
> - **When to wake someone.** Thresholds tied to the risk register.
>
> What you can't automate is whether a risk is tolerable, and who accepts it. Automation's job is to get people the facts while those facts still matter.

**7. Measure a few things that matter.** The SRO needs to know whether security is holding up, without an average score or a spider diagram. A handful of measures, each tied to a risk or a control, is enough. See below.

**8. Think across the Lines of Development.** Para 45 asks for a whole-life approach using the DLOD. Security isn't just equipment. New crews need training on the security procedures (Training). Staff turnover loses knowledge (Personnel). Spares come through a supply chain (Logistics). Data flows to new places over time (Information). A short check across the lines at each annual review catches what a purely technical review misses.

**9. Learn and improve.** Para 45 also asks for a culture of learning and visible improvement. Every incident, near miss and test finding should leave the capability slightly better than before. Write down what you changed because of it.

**10. Plan the exit.** CADMID ends with D for disposal, and so does security. When the capability leaves service: MOD data returned or securely destroyed, with certificates from suppliers (Chapter 5); keys and certificates revoked; accounts closed; the risk register closed with a final note; and the lessons passed to whoever builds the replacement.

## A handover nobody gets ambushed by

Most handovers don't fail on handover day. They fail months earlier, when the project is busy with the new thing and nobody asks the people who will run it.

It isn't malice. A project is funded, measured and thanked for delivering a change. The run team is measured on keeping everything else working, so nobody's plan has a line for the two of them to talk. The first the run team hears is a go-live date and an invitation to a training session.

**It happens on upgrades too.** Take a move from Windows 10 to 11, with Defender for Endpoint rolled out alongside. The project sees a new version of something the support team already knows. The support team sees a new security console, new alerts to sort through, new ways to isolate a device, a new way of building machines and a stack of out-of-date procedures, all on top of the day job. Defender for Endpoint is a separate service that covers both versions of Windows, so bringing it in was a choice, and the choice had a running cost. Somebody should have asked who would pay it.

The government's own project guidance agrees. [The Teal Book's chapter on transition into use](https://projectdelivery.gov.uk/teal-book/home/part-f-solution-delivery/chapter-36-transition-into-use/) wants the transition planned from high-level design, and the person who'll manage the live solution involved from planning onwards.

### Ask the run team four questions

Ask at step 2, again at design, and before any change that lands on them. If the system already exists, ask them first: they know things about it that aren't written down anywhere.

| Question | What a useful answer looks like |
|---|---|
| What will you have to learn? | Named people, named skills, and training finished before go-live, not booked for after it |
| What will you have to do, and how often? | Hours a week, including nights and weekends, set against the hours you've actually got |
| What will you have to rewrite? | The procedures, build guides and call scripts that change, and who has time to change them |
| What can you stop doing? | The old tool switched off, with a date. If the answer is "nothing", the workload has only gone up |

If the hours don't fit, that's a finding, not a grumble. Fund more people, cut the scope, move the date, or put it in the risk register with an owner. An alert nobody has time to read is a control that doesn't work.

### Two things move, and not on the same day

**Ownership of the security position** goes to the Capability Owner before service (para 22). **The day-to-day running** goes to the run team, and that works best after an overlap: the run team does the job, and the delivery team stays close enough to help. Write down the date each one moves. Between "we've left" and "we didn't know it was ours" is where alerts go unread and certificates expire.

### Don't accept it until...

This list is for the run team. Agree it with the project at step 2, so that "not yet" is a planned answer and not a row.

- You've done the job yourself, on the real system, with the delivery team watching and not driving.
- Every admin account, key and certificate has a named holder on your side, and you know when each one expires.
- The delivery team's and testers' own access has an end date.
- Every open fix and dated risk acceptance has an owner who has agreed to be the owner.
- Suppliers know who to call, and who can now give them instructions.
- The hours and the money are in your budget, not in a promise.
- You know who to phone during the overlap, and the day it ends.

If the date can't move, the Capability Owner can take it with gaps, but each gap gets written down with an owner and a date. If a gap leaves a risk outside appetite, it goes to the SRO.

### What the record looks like

> **Notional example.** SPANNER, Sprocket & Daughters and the support team are fictional. The findings and decisions come from [worked example 4](worked-example-remediation.md).

SPANNER is the maintenance tracker from the worked examples. Sprocket runs the application. A five-person support team in equipment support takes the calls, looks after the tablets and does the MOD side of the security jobs. They already look after nine other systems.

| Item | SPANNER handover record |
|---|---|
| Ownership moves | To the Capability Owner, the day before go-live. The in-service DTSL explained R1 to R3 back at the walkthrough, unaided |
| Running moves | To the support team lead, four weeks after go-live. Until then the delivery team answers within the hour |
| New work | Six hours a week: the sync-conflict queue, the nightly stock export check, tablet calls. Two more once Sprocket's admin log feed arrives (C10) |
| Room for it | The old job-tracking spreadsheet stops at go-live, which frees four hours. The other four are funded from the in-service budget |
| Learned | Two of the team shadowed the ITHC retests. All five have handled a practice sync conflict and a "lost" tablet |
| Access | Delivery team admin accounts close when the overlap ends. The testers' support account and the access key they added are already gone |
| Keys and certificates | Break-glass key in Sprocket's safe, two-person log. Three certificates listed with expiry dates, each with a named person on both sides |
| Open fixes | Offline countersign (IT-01): support team lead, tester retest booked in Q1. Older TLS settings (IT-09): Sprocket, dated |
| Acceptances | C05, end of Q1: head of fleet maintenance. C08 and C10, three months: commercial lead and in-service DTSL. Nightly export: SRO, at the first quarterly review |
| Supplier | Sprocket told in writing who can instruct them from which date. Monthly service meeting moved to the support team lead |
| Accepted with a gap | No out-of-hours cover for tablet calls. Paper job cards until then. Sprocket to propose cover within the first quarter |
| Accepted by | Capability Owner and support team lead, both by name, both dated |

The team lead said "not yet" once. At the first walkthrough, the extra hours were "to be absorbed", which is project language for "your problem". It took one conversation and a budget line to fix. It would have been harder to fix after go-live, with a queue of sync conflicts and nobody to read them.

The gap got closed too. It's why [the first quarterly review](worked-example-first-review.md) finds a new subcontractor doing out-of-hours support, and it shows why closing a gap is a change that needs checking like any other.

## The quarterly review that isn't lip service

Every capability on the central CAAT register gets reviewed at least every three months. On paper that's exactly right. Multiply it by a few hundred capabilities and a small central team, and something has to give. What usually gives is the review itself, which shrinks to a score check and a date change.

Nobody designed it that way. The system counts reviews *done*, not decisions *made*, so a review that changed nothing looks exactly as good as one that caught a problem. People respond sensibly to what's counted.

The way out is to stop reviewing the capability and start reviewing the *change*. The register, the controls and the scores were all agreed last time. The only questions worth thirty minutes of anyone's quarter are: what's different now, which risks does it touch, and does anyone need to decide anything?

The DTSL gathers what changed into a short pack beforehand. The meeting walks the pack, rescores only the risks it touches, and sends the SRO one page. The CAAT update comes last on purpose: it's the output of the review, not the review.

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

**[Appendix F: The quarterly review kit](appendix-f-review-kit.md)** has everything you need to run one: the six inputs, a thirty-minute agenda, what comes out, and tables of triggers and escalations to copy into your SMP. [Worked example 6](worked-example-first-review.md) shows a real-looking review from start to finish, in 28 minutes.

### Events beat the calendar

The quarterly review is a safety net, not a schedule. A new exploit for a component on your most serious attack route doesn't become less urgent because the next review is in eleven weeks. So the rule is simple: **when a trigger fires, the review happens then.** The calendar only catches what no trigger caught.

The usual triggers are an exploited vulnerability in a component you use, a threat change on one of your attack routes, an incident or near miss, a significant change, a finding on a top risk, a supplier change, and an acceptance reaching its expiry date. A triggered review is small: it looks only at the risks the event touches. Agree a time to review for each one, and who it escalates to, before you need them. The kit has [starting points for both](appendix-f-review-kit.md#events-that-trigger-a-review).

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
| Handover record | What transferred, to whom, when, the gaps accepted, and the walkthrough notes | In-service ownership |
| Live risk register | Updated at every review and trigger, with acceptances dated | SRO decisions, CAAT, next ITHC |
| Change impact records | One line per change, with the significant ones flagged | Step 2 re-entry, audit |
| Vulnerability and patch records | What was found, what was done, how fast | Measures, risk register |
| Review records | What was asked, what changed, what was decided | CAAT quarterly review, audit |
| Measures | The handful above, against targets from the appetite | SRO, governance boards |
| Disposal record | Data return or destruction, revocations, final register note | Closure, successor capability |

## Good enough looks like

| Field | Good enough | Not yet |
|---|---|---|
| Handover | Walkthrough held; new owner can explain the position unaided; run team has done the job and accepted it by name | Document list with Y/N |
| Review | The "what changed?" questions asked and answered, decisions recorded | Date updated, nothing else |
| Triggers | Defined events that force a review, written in the SMP | Calendar only |
| Change | Every change checked; significant ones re-enter step 2; the run team agrees anything that changes their work | Security consulted "where appropriate" |
| Evidence | Mostly automated, with age tracked | Last tested at acceptance |
| Measures | A few, tied to risks, with targets from the appetite | An average score |
| Disposal | Planned, with data and key handling covered | "Out of scope" |

## The trap

The quarterly ritual: open the record, glance at the scores, change the date, move on. It feels like compliance. It's actually the accreditation failure mode, rebuilt with a new name. The fix isn't more paperwork. It's reviews that ask about change, stay short when nothing has changed, and happen when events demand them.

The second trap is evidence rot. The capability passed every test at acceptance. Five years later, nobody has tested anything since, the patching contract lapsed in year three, and the alerting goes to a mailbox nobody reads. Everything looks fine on paper, because the paper hasn't changed.

The third is the lost handover: the DTSL who knew everything leaves, and the next one inherits a folder and a phone number that no longer works.

## For suppliers

In-service support is where the contract from Chapter 5 earns its keep. Patch within the agreed times, and report against them. Tell the customer about changes before you make them: new subcontractors, new hosting, new locations. When you learn of a vulnerability in your product, tell them promptly, even if you haven't fixed it yet.

And keep your own evidence fresh. If your DCC certificate or other evidence is renewed, send the new one without being chased. Being the supplier who's easy to assure is a competitive advantage.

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
- Has the run team accepted it, with the hours, skills and access to do the job?
- Does every review ask what changed, and record the answer?
- Are escalation triggers written into the SMP, so nobody argues about them on the day?
- Are review triggers defined, beyond the calendar, with a time to review for each, and do they take priority over the next scheduled review?
- Does every change get a security check, with significant changes going back to step 2?
- Is most evidence refreshed automatically, with its age tracked?
- Could you say "are we exposed?" within a day, and have you timed it?
- Does the SRO see a few meaningful measures rather than an average score?
- Is there a plan for disposal?

If yes, your capability is being kept secure, not just kept compliant. And when the next significant change comes along, you'll find yourself back at step 2, with everything you need already in place. That's the loop. That's Secure by Design.
