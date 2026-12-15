> **Unofficial. Not MOD or NCSC endorsed.** All examples are notional. Any resemblance to a real programme would be deeply alarming.

# Chapter 7: Through-life, or the long bit nobody budgets for

Congratulations, the capability is in service. The delivery team has moved on to the next thing, the champagne has been drunk, and the trebuchet has flung its first payload with commendable accuracy.

Now it has to stay secure for twenty years.

This is the step where the old accreditation model quietly fell apart. Annual re-accreditation turned into a last-minute document refresh. Designs went stale. Nobody measured anything. By the time anyone looked properly, the system on the floor bore only a passing resemblance to the system on paper. Secure by Design will go the same way unless step 7 is done properly, and done properly mostly means done simply, so that it actually happens.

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

**5. Review what changed, not what exists.** In service, the quarterly review is the main thing standing between you and the accreditation failure mode (see *The trap*, below). Ask the five "what changed?" questions from Chapter 3, plus one that matters more in service: has any risk acceptance reached its expiry date?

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

The fix isn't more paperwork. It's making the review ask about change, making it short when nothing has changed, and making events, not just the calendar, trigger it.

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
- Are review triggers defined, beyond the calendar?
- Does every change get a security check, with significant changes going back to step 2?
- Is most evidence refreshed automatically, with its age tracked?
- Could you say "are we exposed?" within a day, and have you timed it?
- Does the SRO see a few meaningful measures rather than an average score?
- Is there a plan for disposal?

If yes, your capability is being kept secure, not just kept compliant. And when the next significant change comes along, you'll find yourself back at step 2, with everything you need already in place. That's the loop. That's Secure by Design.
