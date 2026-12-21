> **Unofficial. Not MOD or NCSC endorsed.** All examples are notional. Any resemblance to a real programme would be deeply alarming.

# Chapter 6: Assure, verify, test, or does any of it actually work?

Up to now, everything has been a claim. The risk register says the risks are treated. The control set says the controls exist. The supplier says the signing key is safe. All of it is believable, and none of it is proven.

Step 6 is where claims become evidence. It's also where many programmes discover, a few weeks before go-live, that the IT Health Check wasn't booked, the scope was written by whoever shouted loudest, and the remediation plan is a spreadsheet nobody will ever close.

This chapter is about doing it the other way round: testing what the threat model says matters, feeding every finding back into the risk register, and giving the SRO a decision they can actually make.

## What the policy says

ISN 2023/09 covers step 6 in paragraphs 39 to 43.

| ISN 2023/09 | What it asks for | Who |
|---|---|---|
| Para 39 | Show the SRO and the Cyber Security Assessor that risks are controlled and within appetite, across the lifecycle, before MOD data is used and before go-live | Delivery Team Leader |
| Para 40 | Coordinate with the relevant authorities where the capability interacts with third parties outside MOD | All |
| Para 41a | Verify security requirements and controls at the right design points in the lifecycle | Delivery Team Leader |
| Para 41b | Acceptance tests that assess the security controls and functions | Delivery Team Leader |
| Para 41c | Resolve non-conformances before the capability handles MOD data | Delivery Team Leader |
| Para 42 | Review and act on security test findings, including vulnerability analysis, and share them with Cyber Security Assessors for pan-Defence analysis | Delivery Team Leader |
| Para 43 | Where possible, make security testing repeatable, through automation or a bug bounty approach | Delivery teams (advisory) |

Read para 39 carefully. The test isn't "did we pass the pen test?" It's "can we show the risks are controlled and within appetite?" A clean test report is one piece of evidence for that. It isn't the answer.

The matching Cabinet Office principle is 9 (*embed continuous assurance*), with 5 (*build in detect and respond*) for the recovery and detection tests. In NIST RMF terms this is the Assess and Authorise steps.

## Think of it like this

Back to the extension, one last time. Building control doesn't turn up when you've finished and ask to see the foundations. They inspect the foundations before they're covered, the drains before they're buried, the wiring before the plasterboard goes on. At the end there's a final inspection and a completion certificate.

Assurance works the same way. Verify each thing at the point where it can still be seen and fixed cheaply (para 41a). Test the finished thing as a whole (para 41b). Then someone with the authority signs it off, knowing what's still not perfect.

And the final inspection is targeted. The inspector doesn't test every brick. They check what's most likely to hurt someone if it's wrong.

## Four kinds of evidence

Assurance isn't one test. It's four kinds of evidence, each answering a different question.

| Kind | Question it answers | Examples | When |
|---|---|---|---|
| Design verification | Is the design right? | Design reviews, threat model walkthroughs, code review | At design points, before it's built |
| Control testing | Does each control do what its statement says? | Acceptance tests against the Chapter 4 control statements, configuration checks, supplier evidence | Integration and acceptance |
| Adversarial testing | Can a capable attacker get round the controls? | ITHC: vulnerability assessment, configuration assessment, penetration testing | Before go-live, then periodically |
| Continuous checking | Does it still work today? | Automated configuration and vulnerability scans, monitoring alerts, bug bounty | Through life |

Most programmes over-invest in the third and under-invest in the other three. A penetration test can't tell you that a control is missing from the design, or that it quietly stopped working six months later.

## What you actually do

```mermaid
flowchart TB
    subgraph DTSL[DTSL]
        A1[Verify at<br/>design points]
        A2[Test each control<br/>against its statement]
        A3[Scope ITHC from<br/>the threat model]
        A4[Turn findings into<br/>register entries]
        A5[Assemble evidence<br/>per risk]
    end
    subgraph TEST[Testers: CHECK or specialist unit]
        B1[Threat-led ITHC]
        B2[Retest fixes]
    end
    subgraph ENG[Engineers and supplier]
        C1[Fix or contain<br/>findings]
    end
    subgraph SRO[SRO, with Cyber Security Assessor]
        D1[Decide: accept,<br/>go live, or not yet]
    end
    A1 --> A2 --> A3 --> B1 --> A4
    A4 --> C1 --> B2 --> A5
    A2 --> A5
    A5 --> D1
    D1 --> OUT([Step 7: Through-life])
```

### Step by step

**1. Verify at design points.** Don't wait for the finished system. At each design milestone, walk the threat model against the current design and check that each control from Chapter 4 is actually in it. Fixing a missing control on a whiteboard costs nothing. Fixing it after acceptance costs a contract change.

**2. Test every control against its statement.** Each control in Chapter 4 named its planned evidence. Now produce it. Acceptance tests should include security controls and functions (para 41b), with a clear pass or fail for each, not "observed" or "noted". This is also where you test your own half of any cloud service: Cloud Security Principle 14, secure use of the service, means your accounts, your configuration and your access settings. Nobody else will test those for you.

Include the recovery tests. Can you restore from backup? Does the rollback work? Does the alert reach a human? Detect and respond is a control too, and it fails silently if nobody checks.

**3. Scope the ITHC from the threat model.** An IT Health Check usually means vulnerability assessment, configuration assessment and penetration testing, by an NCSC CHECK provider or a specialist military unit. Both are scarce, which is why Chapter 2 told you to book early. Don't waste the slot.

| Scope set by the loudest voice | Scope set by the threat model |
|---|---|
| "Run a Nessus scan of everything" | "Here are our three most serious attack routes. Try them." |
| "Check the firewall rules" | "Can you get from the maintenance laptop to the targeting software?" |
| "Have a go at privilege escalation" | "Can you get a forged or replayed firing solution accepted?" |
| Same scope as last time | Scope traced to named risks, updated since last time |

Give the testers the threat model, the sequenced attack routes from Chapter 3 and the control statements. Give them objectives, not just IP ranges. A tester who knows what you're worried about will spend their days on that. A tester who doesn't will spend them on whatever is quickest to find.

**4. Turn every finding into a register entry.** This is the step that most often breaks. Findings arrive in a report, get copied into a spreadsheet called "remediation plan", and drift away from the risk register forever.

Instead, triage each finding against the register. Does it show that a control for an existing risk doesn't work? Then that risk's residual score changes. Does it reveal a new attack route? Then it's a new risk, in the Chapter 3 format, with an owner. Either way it gets a decision (fix, contain, accept until a date) and lives in the register, not beside it.

Severity from the tester's report is an input, not the answer. A "medium" finding that sits on your most serious attack route can matter more than a "critical" on a component nobody can reach. [Worked example 4](worked-example-remediation.md) triages a real-looking report this way, finding by finding.

**5. Fix, then prove the fix.** A fix without a retest is a claim again. Plan and fund retests for anything touching a risk above appetite, and use the testers for those where you can. Retesting often stops at criticals and highs, and is often done internally because the budget ran out. Internal retest is fine for lower findings, as long as the evidence is real: a re-run scan, a screenshot of the configuration, a repeated test case. "Fixed, per engineer" isn't evidence. Better still, choose what the testers retest from the risk each finding touches, not from its severity: [worked example 4](worked-example-remediation.md#part-4-deciding-what-to-retest-from-risk) shows the rules and what two tester days buy.

**6. Resolve non-conformances before MOD data.** Para 41c is a hard line. If a control that matters doesn't work, the capability doesn't handle MOD data until it does, or until the SRO has formally accepted the risk with a date.

**7. Share the findings.** Para 42 asks for test findings to be made available to Cyber Security Assessors for pan-Defence analysis. Your finding may be someone else's warning. Share them as a matter of routine, not on request.

**8. Assemble the evidence per risk, and decide.** For each top risk, pull together the controls, their evidence and the residual score. That's the SRO one-pager from Chapter 3: is it covered, can we prove it, is what's left acceptable? The SRO, with the Cyber Security Assessor, then decides: go live, go live with dated acceptances, or not yet.

**9. Make it repeatable.** Para 43 asks for repeatable testing where possible. Turn the control tests into automated checks: configuration scans, vulnerability scans, test cases in the build pipeline. What you automate now becomes step 7's evidence for free.

## Lines of assessment

Who checks the checkers? MOD talks publicly about a second line. The first line follows from who owns the risk. The third line is my experience, not something I can point to in a public document, so confirm it locally.

| Line | Who | What they do | Where that comes from |
|---|---|---|---|
| First | Delivery team and SRO | Do the assurance in this chapter and own the result | ISN 2023/09 makes the delivery team responsible and the SRO accountable |
| Second | Cyber Security Assessors in CySAAS (Cyber Security Assessment & Advisory Services), part of CyDR, the Directorate of Cyber Defence and Risk | Independent assessment of selected projects, at key stages | CyDR lists "Second Line Assessments of selected projects" on GOV.UK. ISN 2023/09 says the Cyber Security Assessor is "responsible for independent assessment" of delivery teams' adherence to SbD |
| Third | Independent third party | Deeper independent assessment, for high-threat cases or on request | The author's experience |

Two things follow from the public wording. The second line chooses which projects it looks at, so most capabilities won't see one in a given year. And the Cyber Security Assessor role took over from the old accreditors (ISN 2023/09 says so in a footnote), but the job is now to assess and advise. The SRO accepts the risk.

The practical point is the same whichever line you're in: the first line's evidence has to be good enough that a spot check finds it in order. If the second line has to redo the assessment, the first line didn't do it.

## Ask for the attack question

When assurance arrives as a checklist, people answer the checklist. That's not cynicism, it's sensible behaviour under a deadline: if the measure of success is a list of questions with yes or no answers, the efficient thing is to find the smallest set of yeses that clears it. The question everyone ends up quietly asking is "what's the least that will satisfy the assessor?", and the answer is usually a document.

Turn it round. For each top risk, agree an *attack question* with whoever will assess you, and do it early, at step 2 when the assurance and test plan is written, not at the gate. An attack question names the bad outcome and asks what stops it. You can't answer it with a policy, only with evidence.

| Checklist question | Attack question |
|---|---|
| Are messages on the radio link authenticated? | Can someone get a firing solution accepted that the battery commander didn't send? |
| Is multi-factor authentication enabled for administrators? | Someone has one administrator's password and phone. What can they do next, and who notices? |
| Is there a patching policy? | A serious flaw is published today in a component you use. When do you know you're exposed, and when is it fixed? |
| Is logging enabled? | Someone tried to tamper with the firmware last Tuesday. Show me how you know. |
| Are backups taken? | The update service is gone tomorrow. How long until the batteries can fire, and when did you last prove that? |

The trebuchet shows why it matters. The checklist question in the first row got a yes at integration, with a passing test. The attack question is what the ITHC scope asked, which is how the replay attack ([F1, in Trebuchet corner below](#trebuchet-corner)) was found. Authentication without freshness answers the checklist and loses to the attacker.

The attack question helps every party:

- **The delivery team** knows what evidence is wanted before building it, so nothing is written twice.
- **The supplier** gets a definition of done that can be shown, not argued about.
- **The assessor** spends their time on the routes that matter, and can say "this route is closed" with a straight face.
- **The SRO** gets an answer in their own terms: can the bad thing happen, and how sure are we?

If an assessor only has a checklist, ask them what would convince them each top risk is under control, and offer the attack question as the format. Most assessors would much rather assess the real thing. They're often handed the checklist for the same reason you are: it's what the process had to hand.

## CAAT scores come from evidence

Step 6 is where CAAT scores should change, because this is where evidence appears. Score each control from what the tests showed, not from what the design intended. A control with no evidence can't sensibly score above 1, however good the design. Chapter 8 sets out a full scoring rubric. For now, the rule is simple: if you couldn't show the tester's report or the test record to a stranger, don't claim the score.

## What you produce

| Artefact | What it is | Feeds |
|---|---|---|
| Design verification records | Review notes showing each control present in the design | Control tests, audits |
| Control test results | Pass or fail per control, against its statement, with evidence | Risk register, CAAT, SRO decision |
| ITHC scope | Objectives traced to named risks and attack routes | The test itself, next year's scope |
| ITHC report | Findings from the testers | Risk register, Cyber Security Assessors |
| Updated risk register | Findings triaged in, residual scores updated from evidence | SRO decision, step 7 |
| Retest evidence | Proof each fix works | Risk register, CAAT |
| SRO decision record | What was accepted, until when, and the go-live decision | Step 7 reviews, handover |

```mermaid
flowchart LR
    CS[Control statements] --> CT[Control tests]
    TM[Threat model] --> SC[ITHC scope]
    SC --> IR[ITHC report]
    CT --> RR[Risk register]
    IR --> RR
    RR --> FX[Fixes and retests] --> RR
    RR --> SRO[SRO one-pagers] --> DEC[Go-live decision]
    RR --> CAAT[CAAT scores]
    IR --> CSA[Cyber Security Assessors]
```

Notice there's no separate remediation spreadsheet. The register is the remediation plan.

## Good enough looks like

| Field | Good enough | Not yet |
|---|---|---|
| Control test | Pass or fail against the control statement, with the evidence attached | "Tested OK" |
| ITHC scope | Objectives traced to named risks, attack routes from the threat model | A list of IP ranges |
| Finding | Linked to a risk (new or existing), with an owner and a decision | A row in a separate remediation spreadsheet |
| Fix | Retest evidence, by the testers for anything above appetite | "Closed, per engineer" |
| Residual score | Updated from test evidence, with rationale | Unchanged since design |
| SRO decision | Per top risk, with any acceptance dated | "Approved for go-live" |
| Sharing | Findings passed to Cyber Security Assessors as routine | On request, eventually |

## The trap

The commonest trap is the test as a ritual. An ITHC is booked late, scoped from last year's template, run against whatever was ready, and reported as "no criticals". The report is filed. The findings go into a remediation spreadsheet that nobody owns. The SRO is told the capability "passed the pen test", which sounds like an assurance statement and isn't one.

The second trap is confusing a clean report with a secure capability. A pen test is a sample, over a few days, by testers who don't know your system as well as you do. No findings might mean no problems. It might also mean the scope missed the one thing that mattered.

The third is the fix that never gets retested. Most of them are fine. The ones that aren't tend to be the expensive ones.

## For suppliers

Make your evidence easy to test. If your control statements are clear and your evidence is ready, acceptance goes quickly and arguments are rare. If they're vague, expect a long acceptance and a lot of "can you just show us".

Welcome the threat-led scope. A test aimed at real attack routes finds the things that would hurt you too, and it's far better to find them in a test than in an incident.

And agree the retest arrangements in the contract, not after the report lands. Who pays for retesting, who does it, and what evidence counts as closed.

## A note on frameworks

Testing and assessment sit across NIST CSF: Identify (the risk assessment and improvement outcomes) and Detect (continuous monitoring), with the tests themselves providing evidence for Protect. ISO/IEC 27001 covers it in clauses 9.1 (monitoring and evaluation) and 9.2 (internal audit). Def Stan 05-138 is assessed at supplier level, through DCC; your capability tests sit alongside it, not inside it. None of these tells you what to test. The threat model does.

## Trebuchet corner

> **Notional example.** The trebuchet, its tests, testers and findings are entirely fictional, invented to show the mechanics.

**Control tests.**

| Control | Test | Result |
|---|---|---|
| C1 Firing solution authentication | Forged and altered messages sent over the radio link | Pass: all rejected |
| C2 Tablet enrolment | Unenrolled tablet tries to join a battery | Pass |
| C3 Alert on rejected solution | Forged message sent; check crew display and log | Pass, but alert took 40 seconds to appear. Engineers fixed to under 2 |
| C4 Firmware signing verification | Unsigned and tampered images offered to the bootloader | Pass |
| C5 Prime's signing process | Supplier evidence from Chapter 5, plus a witnessed release | Pass |
| C6 Solar controller remote access disabled | Configuration check at acceptance | Pass |
| C7 Firmware rollback | Bad image installed, crew rolls back | Pass |
| CSP 14 MOD's use of the update service | MOD accounts and access list checked against the R4 requirement | Pass, after removing two test accounts left from integration |

**ITHC scope.** Booked in month one for month fourteen, as planned in Chapter 2. Three objectives, each traced to the register:

1. Get a forged *or replayed* firing solution accepted by a trebuchet (R1)
2. Get unsigned or modified firmware onto a trebuchet, by any route (R2)
3. From the maintenance laptop, reach and alter the targeting software (the elevation of privilege route from the Chapter 3 threat model)

Plus a standard vulnerability and configuration assessment of the control unit, tablet and update service.

**Findings, triaged into the register.**

| Finding | Tester severity | Register outcome | Decision |
|---|---|---|---|
| F1: An old, validly signed firing solution recorded off the air was accepted when replayed hours later | High | C1 doesn't work as stated: authentication without freshness. R1 residual goes back above appetite | Fix: add message counter and time window. Retested by the CHECK provider: pass. R1 back within appetite |
| F2: The maintenance laptop's local administrator password is shared across all batteries, giving a route to the targeting software | Medium | New risk R5, raised in the Chapter 3 format, owner DTL | Fix: unique passwords per laptop, managed centrally. Internal retest with evidence |
| F3: The update service's web interface accepts an older TLS version | Medium | Linked to R2, but firmware signing (C4) means a tampered download still fails | Accept until the next scheduled update service release, dated. Shared with the Cyber Security Assessor |

F1 is the interesting one. On paper, C1 was a good control, and its integration test passed, because the integration test sent forged and altered messages, not old genuine ones. The testers found it because the scope said "forged *or replayed*", and that came from the threat model's spoofing and tampering rows. A scope of "scan the radio link" would never have found it.

**SRO decision.** The colonel gets three one-pagers, one each for R1, R2 and R5, plus one line on F3's dated acceptance. All three risks are covered, proven and within appetite. The trebuchet goes live, with F3's acceptance on the step 7 review list. The findings go to the Cyber Security Assessor, in case anyone else's radio link authenticates without freshness.

### The goat, briefly

> **Notional example.** Fictional gateway, fictional goat.

The goat's gateway gets a vulnerability scan and one test: from the gateway, can you reach anything else on the regimental network? The answer is no, which is the evidence for its one meaningful control. Two tests, one page, done. Proportionate assurance for a small system is small, but it isn't nothing.

### The drone, briefly

> **Notional example.** Fictional drones, fictional witches, entirely fictional red team.

No CHECK provider has a methodology for telepathic links. The team split the problem. The ground station, recording and tasking system are ordinary IT, so they got an ordinary threat-led ITHC. The novel part got a test designed from the Chapter 3 threat model, by people who understand it: a second, unconnected practitioner as the red team, supervised by the DTSL, trying to listen in, inject a false instruction and plant a false picture.

Pass criteria were agreed before the test, not after: false instructions detected and refused; a planted picture flagged by the cross-check against the drone's own sensors. The first passed. The second passed only when the cross-check was switched on, so it became a mandatory control.

Eavesdropping couldn't be tested convincingly with the people available. That residual uncertainty went to the SRO as a risk in its own right, accepted with a date and a retest. Testing AI systems looks much the same: test the ordinary parts normally, red-team the novel part with people who understand it, set the pass criteria first, and be honest about what you couldn't test. The results, and what the SRO decided, are in [worked example 5](worked-example-medium-system.md#step-6-assure-verify-test).

## Legacy lane

> **Already in service?** For a legacy system, testing *is* the onboarding. The legacy lane's assumption register is your test plan: each inherited assumption is a hypothesis to test against the running system. Scope any ITHC from the assumptions most likely to be wrong and most damaging if they are. Take care with old and operational technology: some legacy systems don't survive active scanning, so start with passive discovery and physical inspection, and agree with the system's owners what's safe before anyone runs a tool. See [The legacy lane](legacy-lane.md).

## Step 6 checkpoint

- Was each control verified in the design before it was built?
- Does every control have a pass or fail test result against its statement?
- Does each top risk have an attack question, agreed with the assessor before the evidence was gathered?
- Was the ITHC scoped from the threat model, with objectives traced to named risks?
- Is every finding in the risk register, with an owner and a decision, and no separate remediation spreadsheet?
- Is every fix that matters retested, with evidence?
- Has the SRO decided, per top risk, with any acceptance dated?
- Have the findings gone to the Cyber Security Assessors?

If yes, you have a capability that's been shown to work, not just described as working. Next, the long bit: keeping it that way.
