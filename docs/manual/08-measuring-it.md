> **Unofficial. Not MOD or NCSC endorsed.** All examples are notional. Any resemblance to a real programme would be deeply alarming.

# Chapter 8: Measuring it, or how to score maturity without guessing

Every chapter so far has said the same thing in different words: give the SRO a few measures that mean something, not an average score. This chapter keeps that promise. It shows how to score maturity in CAAT so that the number means something, a stranger could check it, and the SRO can act on it.

It isn't a step of its own. It's what you do at steps 6 and 7, and at every quarterly review in between. But it gets its own chapter, because it's where most of the guessing happens.

The usual scene goes like this. A workshop. A long spreadsheet. Someone reads out a control. There's a pause. Someone says "we do that, mostly". Someone else says "probably a 2... or a 3?". Everyone looks at the DTSL. The DTSL types 3, because 3 feels safe. Repeat 107 times. The spider diagram looks lovely.

None of that is anyone's fault. People were handed a maturity tool with no guidance on how to score it, and they did their best. This chapter supplies the missing guidance.

It starts with a page for the person who signs the report, because everything else in the chapter exists to give them something real to sign.

## The one-page brief for your SRO

This section is written to the SRO, not to you. Print it, forward it, or leave it artfully on their desk. The rest of the chapter is how you produce what it asks for.

> **For the SRO.** About one page. No acronyms you weren't already issued with.

You own the cyber risk for this capability. Every quarter you'll be asked to endorse a CAAT (Cyber Activity and Assurance Tracker) report through a statement of assurance, and the MOD guidance says plainly that the tracker "does not provide assurance or validation". It records what the team says. Your signature is what turns it into a decision. So it's worth knowing what you're signing.

There are two questions you could be answering when you sign:

| Looking back | Looking forward |
|---|---|
| "Did we follow the rules?" | "What risk am I accepting, and is it within my appetite?" |

Secure by Design exists to answer the second one. That doesn't make rules the enemy. Def Stan 05-138, Defence Cyber Certification and Cyber Essentials are measurable, contracts need them, and meeting them is useful evidence. The trouble starts when a control is in place because it was on a list, not because a risk or requirement needed it. Then you can tick every box and still not know what's left.

### Why green can mislead you

Nobody is trying to fool you. The system rewards passing the next gate, so over time reports get very good at passing gates. Here's where that shows:

| What you're shown | What it can hide | Ask for instead |
|---|---|---|
| A category score of 3.2 | Four strong controls and one at 0. The attacker only needs the 0 | The lowest score in each category, with the range |
| "Target 3" everywhere | Effort spread evenly, whatever the controls protect. Nobody knows where the 3 came from | Each control's target, and the risk that set it |
| Scores up since last quarter | Scores that rose before a gate with no new evidence | What evidence changed, not just what number changed |
| A green RAG | That the report was complete, not that the risk is acceptable | Residual risk per risk, against your appetite |
| A thick evidence pack | Money spent writing documents rather than testing and watching | Test results and monitoring records |
| The same confident paragraph under several controls | Text written once for a template and pasted, true of any system | Evidence that names this capability and couldn't be swapped onto another |

### What to ask for

One page: the gap list. For each control below its target, one line with:

- the risk it affects, and what the gap means for that risk
- the residual risk, and whether it's inside your appetite
- the action, an owner and a date

If every line is inside appetite, you can endorse with a clear conscience. If one isn't, that's the decision you're actually being asked to make: fund the fix, accept the risk for a stated period, or change how the capability is used.

### Five questions before you sign

1. Which controls are below target, and which risks does that touch?
2. For each of those risks, is what's left within my appetite?
3. Where did the targets come from?
4. Show me the evidence for one score I pick. (It should take minutes.)
5. What changed since last quarter, and what evidence changed with it?

### One thing only you can do

Make it safe to report a low score. A control honestly at 1, with evidence and a plan, is a good report. A 3 with nothing behind it is a bad one, however nice it looks on the spider diagram. If the honest 1 gets a harder time, your team will learn to send you 3s, and you'll be signing off risk you can't see.

*End of the brief. Back to the DTSL.*

## What the policy says

The public MOD guidance on CAAT (the Cyber Activity and Assurance Tracker) is short, and worth knowing precisely.

| Source | What it says | What it doesn't say |
|---|---|---|
| MOD, *Assess your risk* | Assess at least every three months, and after changes, new threats or a breach. Two question sets: 54 questions based on the NIST RMF *Prepare* step for the foundation stage, and 108 based on NIST CSF for development and in service | How to score an answer |
| MOD, *Assess your risk* | The 108 security outcomes are the goals to aim for. Each assessment needs an action plan with named owners and dates | What level each outcome should reach |
| MOD, *Assess your risk* | The SRO reviews and endorses reports through a statement of assurance. Only endorsed reports go to major milestones such as business case reviews or Authorisation to Operate | What the SRO should check before endorsing |
| MOD, *CAAT maturity assessments* | The delivery team lead is responsible for the assessment. Evidence is linked, not uploaded: at minimum title, version, date and where it's stored | What counts as good enough evidence for a given level |
| MOD, *CAAT maturity assessments* | The tracker "does not provide assurance or validation of your actions" | Anything else on this |
| ISN 2023/09 paras 29 and 39 | Review cyber risk at least quarterly. Show the SRO that risks are controlled and within appetite | How a maturity score shows that |

That last line on the tracker is the most honest sentence in the whole set. CAAT records what you say. It doesn't check it. Whether the score means anything depends entirely on how you arrive at it.

## Think of it like this

Ask someone how good a driver they are, on a scale of one to five. Most people say four. Now give them a driving test. The examiner doesn't ask how good you think you are. They watch you do specific things and mark each one pass or fail. Mirror check before pulling out: seen or not seen. One serious fault and you fail, however smooth the rest was.

That's the whole idea of this chapter. Turn "how mature are we?" into a set of things an examiner could watch for. Then a level isn't an opinion. It's the highest test you passed.

## Why the usual number doesn't work

Four problems, each fixable.

**Self-rating without evidence.** If a score can be given without showing anything, it measures confidence, not control. Confidence is cheap and tends to go up just before a gate.

**Averages hide the weak spot.** A category with four controls at 4 and one at 0 averages 3.2. That looks healthy. The attacker goes straight to the 0. Averages are designed to smooth out exactly the thing you need to see.

**One target for everything.** "We're aiming for a 3" across every control means the same effort goes into the controls that protect the firing solution and the controls that protect the canteen menu. And where did the 3 come from? Nobody knows. Ask on enough programmes, in enough organisations, and you hear it everywhere, always as something "they" said. It isn't in the CAAT guidance. It may be an urban myth, or Secure by Design's very own Mandela Effect: a whole community vividly remembers being told to aim for a 3, and nobody can find where. It spread because it felt reasonable, which is exactly how urban myths spread.

**A number with no route to a decision.** The SRO is shown a spider diagram. What should they do about it? Nothing in the diagram says which risk is affected, or what would close the gap. So the SRO endorses it, because what else can they do.

The fixes: evidence tests per level, the weakest link instead of the average, targets set from risk, and every gap traced to a risk the SRO already understands.

## The rubric

Each level is a pass/fail test with evidence a stranger could check. Levels are cumulative: you can't be at 3 without passing 2. The scale here runs 0 to 4. Some local versions of CAAT have used different scales, so if yours has a 5, read 5 as "4, sustained for a year and shared beyond the capability".

| Level | Name | Pass when you can show... | Example evidence |
|---|---|---|---|
| 0 | Not there | Nothing. The control doesn't exist, or nobody knows if it does | None |
| 1 | Exists | The control exists in some form, even if partly, informally or only in places | A design note, a screenshot, a person who can describe it |
| 2 | Owned and traced | A written control statement, a named owner, traced to at least one risk or requirement, in place across the whole boundary, and tested at least once with a recorded result | Control set entry, test record from Chapter 6, risk register link |
| 3 | Proven over time | It has worked as designed across at least two review cycles, with records from each cycle, and exceptions were handled when they happened | Logs, tickets, scan reports or retest records from each cycle, dated |
| 4 | Measured and improved | It has a measure with a target, the measure is reviewed, and at least one change has been made because of what the measure or a finding showed | Measure history, the change record that came from it, automated evidence |

Notice what moves you up. Not better documents. At 2, the control is owned and has been tested. At 3, it has kept working. At 4, someone is watching how well it works and acting on it. That's what maturity actually means, and it maps directly onto the steps: 2 comes out of step 6, 3 and 4 come out of step 7.

### Four rules that stop the drift

**1. No evidence, no score above 1.** If you can't produce something a stranger could check, the control scores 1 at most, however confident everyone is. This is the single rule that does the most good. Use the MOD evidence minimum as your test: title, version, date and location. If you can't fill in those four fields, you don't have evidence.

**2. Evidence has a sell-by date.** Level 3 and above need evidence from the current review cycle. If the newest evidence is older than that, drop one level until it's refreshed. This is where the automation from Chapter 7 pays off: evidence that refreshes itself never goes stale.

**3. Weakest link, not average.** When scores roll up from outcome to category, report the lowest score in the category, with the spread next to it. "Protect: 1 (range 1 to 4)" tells the truth. "Protect: 3.2" doesn't. If the tool averages automatically, put the minimum alongside it in the report.

**4. Inherited controls carry their source's evidence.** Where a control is inherited from the enterprise, a cloud provider or a supplier (Chapters 4 and 5), score it on their evidence, checked for scope. If you can't get their evidence, you can't score it above 1, and that's a supplier conversation, not a scoring one.

### Spotting recycled evidence

Rule 1 has a loophole: evidence that exists, has all four fields, and says nothing about this capability. A paragraph written for another system, or for no system in particular, gets pasted into the evidence column because the deadline is Friday and the template needed filling. It happens wherever teams are short of time and long on templates, which is most places.

Reuse isn't the problem. Reusing one source artefact to answer many frameworks is the whole point of map once, comply many. The problem is reusing a *claim* that was never true of this capability, or has stopped being true.

The quickest check is the **swap test**: replace the capability's name in the evidence with another capability's name. If the text is still just as true, it isn't evidence about this capability. "Access to the system is controlled in line with JSP 440 and the principle of least privilege" passes the swap test for every system in Defence, so it proves nothing about yours. "Twelve accounts on the update service, reviewed on 3 March, two removed, list attached" fails it, which is what you want.

Other signs, any of which should send you back to the source:

| Sign | What it usually means |
|---|---|
| The same paragraph answers several different controls | Someone wrote one answer and spread it thin |
| Another system's name, supplier, site or diagram appears in the text | Copied from a previous programme, and not checked |
| Evidence dated before the capability or component existed | Describes a predecessor, a template or an intention |
| Every item has the same date | Written in one sitting for the gate, not produced by the control working |
| Text unchanged since last cycle while the score went up | The score moved without the evidence. Rule 2 applies |
| Describes what *will* happen or *should* happen | A plan or a policy, not a record |
| No numbers, names, counts or results anywhere | Nothing a stranger could check |

Evidence that fails the swap test scores as no evidence: 1 at most. Don't treat it as misconduct. Treat it as a sign that the control owner hasn't been asked for the right thing, and ask for the record the control produces when it works: the log, the ticket, the test result, the list.

For the DTSL, the cheapest defence is to ask for evidence in a form that can't be recycled: a dated record from the system, not a description of it. For the second line, the swap test takes seconds, which makes it the obvious first check on any sample.

## Targets from risk, not habit

The target for each control comes from the risks it treats. Take the worst risk the control helps treat, look at its impact on the Chapter 3 scale, and read off the minimum target.

| Impact of the worst risk the control treats | Minimum target | Why |
|---|---|---|
| 5 (severe) | 3, or 4 if the threat is capable and adapting | You need proof it keeps working, and someone watching it |
| 4 (major) | 3 | Proof it keeps working |
| 3 (moderate) | 2 | Owned, traced and tested |
| 1 or 2 (minor) | 1 or 2 | Proportionate. Don't gold-plate |
| Treats no risk or requirement | Out of scope | This book's view: if no risk or requirement needs it, leave it out and record why |

Two things follow. First, a target of 2 is a perfectly good target for a lot of controls, and saying so out loud saves real money. Second, the controls that protect the capability's worst outcomes get held to a higher standard than 3 might suggest. Risk-based targets aren't easier. They're aimed.

The legacy lane adds one more input: remaining life. A system leaving service in eighteen months doesn't need to climb two levels. It needs its worst risks contained and watched.

## What you actually do

```mermaid
flowchart TB
    subgraph OWN[Control owners]
        A1[Gather evidence<br/>for each control]
    end
    subgraph DTSL[DTSL]
        B1[Set targets from<br/>the risk register]
        B2[Score against the<br/>evidence tests]
        B3[Roll up by weakest link,<br/>trace gaps to risks]
        B4[Action plan: owner<br/>and date per gap]
    end
    subgraph SRO[SRO]
        C1[Read the gap list,<br/>decide, endorse]
    end
    subgraph TWO[Second line]
        D1[Spot check a sample<br/>of scores]
    end
    B1 --> B2
    A1 --> B2
    B2 --> B3 --> B4 --> C1
    C1 --> D1
    D1 -. score not supported .-> B2
```

### Step by step

**1. Set the targets first.** Before anyone scores anything, set each control's target from the risk register, using the table above. Do it once, then revisit only when the risks change. If you score first and set targets afterwards, the targets will mysteriously end up one below the scores.

**2. Collect evidence before the meeting, not in it.** Each control owner links their evidence against the four MOD fields. No link, no claim. A scoring session where people go looking for evidence live is a session that will drift towards 3.

**3. Score by test, not by feel.** For each control, start at 1 and ask whether the level 2 test passes. If it does, try 3. Stop at the first fail. It takes less time than debating the number, because each question has a yes or no answer.

**4. Roll up by weakest link.** Report each category at its lowest score, with the range.

**5. Trace every gap to a risk.** For each control below target, write one line: which risk it affects, what the gap means for that risk, and what would close it. This is the bit that turns a score into something the SRO can use.

**6. Write the action plan.** The MOD guidance asks for one, with owners and dates. One line per gap, nothing more.

**7. Give the SRO the gap list, not the spider.** The SRO's statement of assurance is a real decision, and it should be made on the real information: which controls are below target, which risks that leaves partly covered, and what's being done. That's the same three-question page from Chapter 3. If the SRO wants the spider diagram too, fine, but it goes at the back.

**8. Be ready for the second line to check a sample.** CyDR's second line assesses selected projects, so you may never be picked. Score as if you will be. A spot check should pick a few scores and ask for the evidence. If the first line has done the job, that takes minutes. If a score isn't supported, it drops, and the reason goes back into the next scoring round.

## What you produce

| Artefact | What it is | Feeds |
|---|---|---|
| Target set | Each control's target, with the risk that set it | Scoring, SRO decisions |
| Scored control set | Each control's level, the test it passed, and evidence links with date | CAAT record, audit, second line |
| Gap list | Controls below target, the risk each affects, what would close it | SRO statement of assurance, action plan |
| Action plan | One line per gap with owner and date | CAAT, next review |

```mermaid
flowchart LR
    RR[Risk register] --> T[Targets]
    CS[Control set and<br/>test evidence] --> S[Scores]
    T --> G[Gap list]
    S --> G
    G --> SRO[SRO statement<br/>of assurance]
    G --> AP[Action plan]
    S --> CAAT[CAAT record]
    AP --> CAAT
```

Nothing new is written for scoring. Every input already exists if you followed Chapters 3 to 7. Map once, comply many.

## Good enough looks like

| Field | Good enough | Not yet |
|---|---|---|
| Target | Set per control from the risk it treats, with the reason | 3 everywhere |
| Score | The highest test passed, with the test named | A number agreed in a meeting |
| Evidence | Title, version, date and location, from the current cycle for 3 and above | "It's on the SharePoint somewhere" |
| Specific | Passes the swap test: counts, names, dates and results from this capability | A paragraph that would be just as true of any system |
| Roll-up | Weakest link with range | Average |
| SRO report | Gap list traced to risks, with actions | Spider diagram |
| Second line | Sample checked, unsupported scores dropped | Not checked, or redone from scratch |

## The trap

The commonest trap is scoring the intention. The design is good, the team is capable, the control is definitely going to work, so it's a 3. It isn't. It's a 1 with a good plan. Score what you can show today, and let the plan carry the hope.

The second is score inflation before a gate. Scores rise in the month before a business case review and fall back afterwards. If your scores move without any new evidence appearing, they were never measuring anything.

The third is the reverse: punishing honesty. If a DTSL reports a control at 1 with a clear plan and gets a harder time than a colleague who reports a 3 with nothing behind it, everyone learns to report 3. SROs and boards set the incentive. A low score with evidence and a plan is a good report. Say so.

## For suppliers

You'll rarely score CAAT yourself. You will be asked for the evidence behind it. The rubric tells you what's useful: a control statement, a named owner, a test record, and records from each period since. Give dated, located evidence and your customer can score you properly. Give a policy document and you'll be scored at 1, fairly.

Def Stan 05-138 works differently. Its controls are met or not met at the level your contract requires, which is closer to a driving test than a maturity scale. Where your 05-138 or DCC evidence covers a control in the customer's set, say which, so it can be inherited rather than asked for again.

## A note on frameworks

The rubric is framework-neutral: it scores any control, whatever its index reference. A few comparisons help.

NIST CSF has Implementation Tiers (Partial, Risk Informed, Repeatable, Adaptive), but they describe an organisation's overall approach to cyber risk, not individual outcomes. Scoring each CSF outcome on a tier-like scale is a local adaptation, which is fine, as long as you know it is one. CAF takes a different approach: each outcome is achieved, partially achieved or not achieved, judged against indicators of good practice. That's much closer to this chapter's pass/fail tests, and if your capability also reports against CAF, the evidence is the same. The CMMI family is where most people's idea of "levels" comes from. Its lesson that still holds is that each level should be defined by what you can observe, not what you aspire to.

## Trebuchet corner

> **Notional example.** The trebuchet, its scores, its colonel and everything else here are entirely fictional.

End of the first year in service. The in-service DTSL scores seven controls plus the R5 fix (unique maintenance laptop passwords, from Chapter 6).

| Control | Treats | Target | Score | Why |
|---|---|---|---|---|
| C1 Firing solution authentication | R1 (impact 5) | 4 | 3 | Worked across all four quarters, with replay protection retested. No measure yet. Gap |
| C2 Tablet enrolment | R1 (impact 5) | 3 | 3 | Enrolment records every quarter |
| C3 Alert on rejected solution | R1 (impact 5) | 3 | 3 | Exercised twice; Training gap found and fixed (Chapter 7) |
| C4 Firmware signature check | R2 (impact 5) | 3 | 3 | Every release verified, logs kept |
| C5 Prime's signing key in an HSM | R2 (impact 5) | 3 | 3 | Supplier evidence renewed this year, scope checked |
| C6 Solar controller remote access disabled | R3 (impact 4) | 3 | 2 | R3 closed at acceptance, but only for as long as C6 holds. Checked at acceptance only; annual check added in Q4, so 3 next year |
| C7 Firmware rollback | R2 (impact 5) | 3 | 2 | Tested at integration, never since. Gap |
| R5 fix: unique laptop passwords | R5 (impact 3) | 2 | 2 | Centrally managed, checked once |

Roll-up for Protect: 2 (range 2 to 3). Leaving out C3, which is a Detect control, an average would have said about 2.6 and hidden C6, C7 and the R5 fix.

**The colonel's page.** Three gaps. C1 is one level short of its target: R1 is covered and proven, but nobody yet measures how often solutions are rejected in the field, so a slow-building attack could go unnoticed. Action: add the measure, owner the in-service DTSL, next quarter. C6 has a gap because its evidence is old, already fixed by the annual check. C7 has a gap because rollback hasn't been exercised in service: if a bad update ever lands, nobody knows the crews can still do it. Action: rollback drill at the next battery exercise.

The colonel endorsed the report in ten minutes and asked one question: "Why is C1's target 4?" Because R1 is the one where the enemy is clever and keeps trying. Fair enough, said the colonel. That's a conversation about risk, which is the only conversation worth having.

### The goat, briefly

> **Notional example.** Still fictional. The goat has now retired, but its gateway lives on.

Most of the gateway's risks are impact 2: a music outage and some mild embarrassment. Those controls target 1 or 2. The exception is the network segment, which guards the regiment's network rather than the music, so it targets 3. The scoring took twenty minutes. Nobody tried to get the brass band to a 3. The whole story is in [worked example 3](worked-example-small-system.md).

## Legacy lane

> **Already in service?** Score legacy systems with exactly the same tests, and resist the urge to be kind. A patching control on an unsupported operating system is a 1, honestly. Set targets from risk and remaining life, and where a control can't reach its target, the gap line says so and points to the containment and its dated acceptance. A low score with a contained risk is a defensible answer. A 3 with nothing behind it on a system the vendor abandoned is not. See [The legacy lane](legacy-lane.md).

## Measuring it: checkpoint

- Is every control's target set from the risk it treats, with the reason written down?
- Is every score the highest test passed, with evidence a stranger could find from the four MOD fields?
- Is evidence for level 3 and above from the current cycle?
- Does every piece of evidence pass the swap test, naming something specific to this capability?
- Do roll-ups report the weakest link, not the average?
- Is every gap traced to a risk, with an owner and a date?
- Does the SRO endorse on a gap list, not a spider diagram?
- Would a second-line spot check find your evidence in minutes?

If yes, your CAAT score means something. It's no longer a feeling with a number attached. It's a measurement, and the SRO can make a real decision on it.

## Sources

- MOD, *Secure by Design: assess your risk*, digital.mod.uk
- MOD, *Secure by Design: CAAT maturity assessments*, digital.mod.uk
- MOD, ISN 2023/09 *Secure by Design Requirements*, GOV.UK, paras 29 and 39
- NIST, *Cybersecurity Framework 2.0*, section on CSF Tiers
- NCSC, *Cyber Assessment Framework*, ncsc.gov.uk
