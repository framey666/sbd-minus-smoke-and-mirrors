> **Unofficial. Not MOD or NCSC endorsed.** All examples are notional. Any resemblance to a real programme would be deeply alarming.

# Chapter 3: Risk management, or the bit everyone thinks they've already done

Ask a programme whether it manages its cyber risk and the answer is always yes. Ask to see the risk register and you'll usually get one of two things. Either a spreadsheet of fifty generic risks copied from a template ("Risk: malware"), or a list of things the team hasn't done yet, written as risks ("Risk: no firewall").

Neither is risk management. The first can't tell you anything specific about this capability. The second is a to-do list wearing a hat.

This chapter is the heart of the book. Everything before it was preparation; everything after it depends on it. If the risks are right, the controls follow, the tests make sense, and the SRO can make an informed decision. If the risks are wrong, the rest is decoration.

## What the policy says

ISN 2023/09 covers step 3 in paragraphs 23 to 29. In summary:

| ISN 2023/09 | What it asks for | Who |
|---|---|---|
| Para 23 | Cyber risk management is how risk decisions get made and how the SRO knows what needs addressing | All |
| Para 24 | Risks actively managed throughout the lifecycle and kept within MOD's risk appetite | SRO |
| Para 25 | Risk analysis is continuous, and the project can evidence it | All |
| Para 26 | Risk assessments carried out, recorded in a risk register and regularly reviewed, including how the capability interacts with others | Delivery Team Leader |
| Para 27a-d | The register is kept through life, includes all controls that mitigate risks, names an accountable owner for every risk, and identifies risks that transfer into service | Delivery Team Leader |
| Para 28 | The register is available to specialist security teams, auditors such as CyDR and Defence Internal Audit, the Infrastructure and Projects Authority, and TLB security teams | Delivery Team Leader |
| Para 29 | Cyber risk reviewed with the DTL, and Cyber Security Assessors where needed, at a frequency that suits the risk and at least quarterly | DTSL |

Two phrases are worth underlining. Para 25: the project must be able to *evidence* continuous risk analysis. Para 27b: the register includes *all controls used to mitigate risks*. Together, those mean a register that traces each risk to its controls and shows when it was last looked at properly. That's the standard this chapter works to.

The matching Cabinet Office principle is 3 (*adopt a risk-driven approach*), with 1 (*create responsibility*) for ownership and 9 (*embed continuous assurance*) for the reviews. In NIST RMF terms this is the system-level risk assessment, task P-14, carried on through the Monitor step.

## Think of it like this

You want to stop your house being burgled.

The **threat assessment** is working out who might want to. An opportunist trying door handles is different from someone who knows you keep the family silver in the dining room.

The **threat model** is working out how they'd get in. Back door, side gate, the window you leave open in summer, the spare key under the flowerpot that everyone knows about.

The **risk assessment** is putting the two together and deciding how much each route worries you, given what's inside and how much loss you can stomach.

**Risk treatment** is choosing what to do: a better lock, a dog, a light, insurance, or moving the silver somewhere else. Or deciding that the shed isn't worth worrying about.

That's all risk management is. The rest is writing it down clearly enough that someone else can check your reasoning.

## What you actually do

```mermaid
flowchart TB
    subgraph DTSL[DTSL]
        A1[Threat assessment:<br/>who and why]
        A2[Threat model:<br/>how, along each data flow]
        A3[Assess and score risks<br/>against appetite]
        A4[Run the risk register]
    end
    subgraph SUP[Supplier and engineers]
        B1[Explain the design,<br/>data flows and weak spots]
        B2[Propose treatments]
    end
    subgraph DP[Data protection]
        E1[DPIA if personal data]
    end
    subgraph SRO[SRO and risk owners]
        C1[Own each risk]
        C2[Decide treatment<br/>or accept]
    end
    A1 --> A2
    B1 --> A2
    A2 --> A3
    E1 --> A3
    A3 --> C1
    C1 --> B2
    B2 --> C2
    C2 --> A4
    A4 --> OUT([Step 4: Define controls])
    A4 -. quarterly and on change .-> A3
```

### Step by step

**1. Categorise what matters.** Take the data and components from the step 1 context statement and give each a confidentiality, integrity and availability impact rating. Three levels is plenty. This is your asset categorisation. If any of it is personal data, start a DPIA now (UK GDPR Article 35), because it will raise risks you'd otherwise miss.

**2. Assess the threat.** Who might want to harm this capability, what could they realistically do, and why would they bother? Think in a handful of actor types: hostile states, criminals, hacktivists, insiders, and plain accidents. For MOD capabilities, ask the Capability Owner about a focused threat assessment (ISN 2023/09 footnote to para 21b). Don't invent intelligence you don't have; state your assumptions and get them checked.

**3. Model the threat.** Take the boundary diagram from step 1 and walk every data flow and every trust boundary. For each, ask how it could be attacked. STRIDE is a simple prompt list: Spoofing, Tampering, Repudiation, Information disclosure, Denial of service, Elevation of privilege. For the most serious routes, sequence the attack using MITRE ATT&CK tactics or the Lockheed Martin Cyber Kill Chain, so you can see where you'd detect or stop it. That sequencing pays off twice: it shows where controls belong in step 4, and it gives the testers a real scenario in step 6.

**4. Write the risks.** Turn the credible attack routes into risk statements. One good format:

> Because of *[cause or weakness]*, *[threat actor]* could *[event]*, leading to *[impact on the mission]*.

That forces a cause, an actor, an event and a consequence into every risk. "Risk: malware" fails the test. "Because firmware updates are not signed, a hostile state could push modified firmware through the supplier's update service, leading to inaccurate firing" passes it.

**5. Score the risks.** Use the method from step 2: likelihood and impact on defined scales, tied to the appetite. Keep it honest and simple. A five-point scale with written definitions beats a decimal score with three significant figures and no reasoning. Write one line of rationale for each score, so the next person can disagree with you sensibly.

**6. Assign owners.** Every risk gets one accountable owner, by name (para 27c). Usually the SRO for the big ones, with others for the rest. An owner who doesn't know they own a risk isn't an owner.

**7. Decide treatment.** For each risk, the owner picks one of four options, the familiar four Ts from HM Treasury's Orange Book: **treat** it with controls, **tolerate** it within appetite, **transfer** it (to a supplier, an insurer, or another part of MOD that agrees to take it), or **terminate** the activity that causes it. Treat is the usual answer, but not the only one. Terminating a risky feature nobody really needs is often the cheapest control there is.

**8. Trace and record.** For every treated risk, record the controls that mitigate it (para 27b), and later the evidence that those controls work. This trace, from threat to risk to control to evidence, is the backbone of the whole book.

```mermaid
flowchart LR
    T[Threat<br/>who and how] --> R[Risk<br/>cause, event, impact]
    R --> C[Control<br/>what reduces it]
    C --> E[Evidence<br/>proof it works]
    E --> RR[Residual risk<br/>for the SRO]
    RR -. outside appetite .-> C
```

If a control doesn't trace back to a risk or a documented requirement, ask why it's there. If a risk has no control and isn't being tolerated, ask who decided that.

## What you produce

| Artefact | What it is | Feeds |
|---|---|---|
| Asset categorisation | Data and components with C, I and A impact ratings | Risk scoring, control selection, asset register |
| Threat assessment | Who might attack, with what capability and intent, with assumptions stated | Threat model, risk likelihood |
| Threat model | Attack routes along data flows and trust boundaries, key routes sequenced | Risk statements, control placement, ITHC scope |
| DPIA | Data protection impact assessment, where personal data is involved | Risk register, privacy controls |
| Risk register | Each risk with statement, owner, scores, treatment, controls, evidence and review date | Controls (step 4), CAAT, SRO decisions, testing scope, service handover |
| SRO risk view | One page per top risk, for decisions | Risk acceptance, governance boards |

## Good enough looks like

Here's what a risk register entry needs, and no more.

| Field | Good enough | Not yet |
|---|---|---|
| Threat model | A dated diagram with trust boundaries and data flows; every register risk sits on a flow, and every flow has a risk or a written reason | A network diagram with red arrows on it |
| Risk statement | Cause, actor, event and impact, in one sentence | "Malware", "Cyber attack", "Insider threat" |
| Owner | One named person who knows they own it | A team, a role, or "SRO" with no name |
| Inherent score | Likelihood and impact before controls, with one line of rationale | Two numbers and no reasoning |
| Treatment | Treat, tolerate, transfer or terminate, and who decided | Blank, or "mitigate" for everything |
| Controls | The specific controls, each with its index reference | "See controls matrix" |
| Evidence | Where the proof that each control works will be, or is | Nothing until test |
| Residual score | Likelihood and impact after controls, with rationale | Same as inherent, or suspiciously low |
| Review | Date last reviewed properly, and the trigger for the next review | "Ongoing" |
| Into service | Whether the risk transfers to the Capability Owner (para 27d) | Not considered |

Ten to twenty specific risks is typical for a large programme at this stage. Fifty generic ones is a warning sign. Three is optimism.

## Reviews that mean something

Para 29 sets a floor of quarterly reviews. The risk is that quarterly turns into ritual: open the spreadsheet, check nothing has changed colour, update the date, close it. That's exactly how accreditation lost its value, and it would be a shame to rebuild the same problem with a new name.

A review is meaningful when it asks what has changed since last time:

- Has the threat changed, or our view of it?
- Has the design, boundary or supplier changed?
- Did any test, incident or vulnerability tell us something new?
- Is each control still working, and do we have fresh evidence?
- Is any residual risk now outside appetite?

If every answer is no, the review takes ten minutes and that's fine. Record that you asked. If any answer is yes, rescore the affected risks. Reviews should also be triggered by events, not just the calendar: a significant change, a serious vulnerability in a component you use, or an incident anywhere similar.

Para 26 also asks you to consider how the capability interacts with others. A risk you've accepted might land on someone else's capability. Tell them.

## What the SRO actually needs

Most SROs are double-hatted, and security is not their day job. They don't need the register. They need a clear view of the risks that matter and a decision to make.

For each top risk, give the SRO one page that answers three questions:

| Question | Answer | If "partly" |
|---|---|---|
| Is it covered? | Yes, partly or no | Which part isn't, and who's fixing it |
| Can we prove it? | Yes, partly or no | What evidence is missing, and when it will exist |
| Is what's left acceptable? | Yes or no, against the appetite | What decision the SRO needs to make |

That's it. No average scores, no spider diagrams, no maturity levels rolled up across unrelated controls. A residual risk per risk, in words, against an appetite they set. That's something a busy colonel can actually decide on.

Chapter 8 has [a one-page brief you can hand to your SRO](08-measuring-it.md#the-one-page-brief-for-your-sro), explaining why they should ask for this page rather than a dashboard.

## The trap

The template register. Fifty risks copied from another programme or a generic library, scored in an afternoon, owned by "the SRO", reviewed by changing the date. It looks thorough. It tells you nothing about this capability, and because it looks thorough, nobody questions it.

The other trap is writing risks as missing controls. "Risk: no multi-factor authentication" presupposes the answer and hides the question. What's the actual harm, and is MFA the best way to reduce it? Write the risk properly and you might find a better, cheaper answer.

## For suppliers

The supplier usually knows the design better than anyone, so the threat model is where supplier input matters most. Bring your engineers to the threat modelling sessions. Tell the DTSL where the weak spots are before a tester does.

You'll also hold risks of your own, in your own systems, that affect the MOD capability. Agree early which risks transfer to you, write them into the register with you as owner, and make sure the contract reflects it. A transferred risk that the supplier doesn't know about has not been transferred. It's been mislaid.

## A note on frameworks

Risk assessment sits in NIST CSF's Identify function (ID.RA in both CSF 1.1 and 2.0), with risk management strategy under Govern in CSF 2.0. ISO/IEC 27001 covers it in clause 6.1.2. Def Stan 05-138 has its own risk management requirements. The book's lens scripts will show the mappings. None of them tells you what your actual risks are. Only the threat model does.

## Trebuchet corner

> **Notional example.** The trebuchet, its threat actors and its risks are entirely fictional. The threat actors in particular are invented and don't represent any real assessment.

**Threat assessment (summary).** The trebuchet's most capable likely adversary is a hostile state with an interest in degrading allied artillery, able to target suppliers and their update infrastructure. Criminal groups are interested in the supplier's cloud tenancy for ransom rather than the trebuchet itself. An insider at the solar controller subcontractor is possible but unassessed. And the Catapult Collective, a rival guild of siege engineers, would mainly like the design. Assumptions are stated, and the Capability Owner has been asked for a focused threat assessment to confirm them.

**Threat model (the picture).** Start with the boundary diagram from Chapter 1 and draw the trust boundaries on it as boxes. Every arrow that crosses a box is a data flow worth asking about. Then label each flow with the risk it carries and the controls that answer it.

```mermaid
flowchart LR
    subgraph BAT[Battery: MOD's side]
        TAB[Targeting tablet]
        TRE[Trebuchet control unit]
        LAP[Maintenance laptop]
        SOL[Solar controller]
    end
    subgraph PRIME[Prime and its cloud provider]
        UPD[Firmware update service]
        LOG[Fault-log store]
    end
    SUB[Solar controller subcontractor]
    TAB -- "firing solution, radio: R1, message authentication" --> TRE
    UPD -- "firmware: R2, signed firmware" --> TRE
    SUB -. "remote access: R3, disabled at build" .-> SOL
    LAP -- "maintenance" --> TRE
    TRE -- "fault logs: no owner yet" --> LOG
```

How to read it: each box is a trust boundary, where control passes from one party to another. Each labelled arrow is a data flow that crosses one. A risk sits on the flow it attacks, and the controls that answer it sit next to it. Two arrows are deliberately left without a risk. The maintenance laptop got a STRIDE line below, and it turns into a risk later, in Chapter 6. Nobody owns the fault logs, and Chapter 4 finds out why that matters.

A threat model is good enough when every risk in the register has a route on the picture, and every arrow on the picture has either a risk or a written reason it doesn't matter.

**Threat model (one data flow).** The firing solution travels from the targeting tablet to the trebuchet over a short-range radio link.

| STRIDE | How it could happen | Sequenced? |
|---|---|---|
| Spoofing | A rogue tablet sends firing solutions | Yes: key route |
| Tampering | A solution is altered in transit | Yes: key route |
| Repudiation | Nobody can show which tablet sent which solution | No |
| Information disclosure | Solutions intercepted, revealing targets | No |
| Denial of service | Radio jammed, battery falls back to manual aiming | No: accepted, manual fallback exists |
| Elevation of privilege | Maintenance laptop used to change targeting software | Yes |

**Risk register (three entries).**

| Field | R1 | R2 | R3 |
|---|---|---|---|
| Statement | Because firing solutions are not authenticated, a hostile state with radio access could inject or alter a solution, leading to rounds landing on own forces | Because firmware updates come from the supplier's cloud service, a hostile state that compromises the supplier could push modified firmware, leading to inaccurate or unsafe firing across the fleet | Because the subcontractor's solar controller has undocumented remote access, an insider or attacker could disable charging, leading to batteries unable to fire |
| Owner | The colonel (SRO) | The colonel, with the prime's security manager | Delivery Team Leader |
| Inherent | Likelihood 3, impact 5 | Likelihood 3, impact 5 | Likelihood 2, impact 4 |
| Treatment | Treat | Treat, partly transfer to prime by contract | Treat, and terminate the remote access if not needed |
| Controls | Message authentication on the radio link; tablet enrolment | Signed firmware verified on the trebuchet; supplier update service hardened and monitored | Remote access disabled at build; configuration check at acceptance |
| Evidence | Integration test results, then ITHC | Signing test at integration; supplier assurance at step 5 | Acceptance configuration record |
| Residual | Likelihood 1, impact 5: within appetite if evidence holds | Likelihood 2, impact 5: outside appetite until supplier assurance done | Likelihood 1, impact 4 |
| Review | Quarterly, and on any radio change | Quarterly, and on any supplier change | At acceptance |
| Into service | Yes | Yes, with supplier | No, if closed at acceptance |

Look at R2. It's outside appetite until step 5 is done, and the SRO knows it, in one sentence. That's an honest register. It also tells the programme exactly where to spend its next pound.

Notice too that the jamming route was *tolerated*, not treated, because there's a manual fallback and the colonel was content. That decision is written down, with a name against it. Not every risk needs a control. Every risk needs a decision.

### The goat, briefly

> **Notional example.** Fictional gateway, fictional goat, real reasoning.

The goat's gateway has four risks. The only one above appetite is that the gateway sits on a shared network and could be used as a way in to more important things on it. Treatment: put it in its own segment. One risk, one control, one bit of evidence. Small systems don't need small versions of big registers. They need the few risks that matter. The goat's full register, and the rest of its seven steps, are in [worked example 3](worked-example-small-system.md).

### The drone, briefly

> **Notional example.** Fictional drones, fictional witch, fictional rival practitioners. The reasoning is real.

There's no attack catalogue for telepathic links. So the team started from the harm set in Chapter 1, a commander acting on a false picture, and worked backwards through every interface: the tasking going in, the link, the witch, and the recording coming out. That gave four threats: a rival practitioner listening in, a false instruction slipped into the link, the witch being deceived about what she sees, and the witch being coerced.

The third one is the interesting one. Nothing is "hacked". The system works perfectly and believes the wrong thing. That's exactly the shape of the attacks on AI and machine learning systems (poisoned training data, inputs crafted to fool a model, prompt injection), and it's why the drone is in this book. If your capability includes AI, the drone is your stand-in. Use MITRE ATLAS, the ATT&CK-style catalogue of attacks on AI systems, the way the trebuchet uses ATT&CK.

Nobody could score the likelihood with confidence, so the team scored it high, wrote down why, and flagged each one as an assumption for step 6 to test. An honest "we don't know yet" beats a precise number made up in a workshop. The full register, and how the unknowns were dealt with, is in [worked example 5](worked-example-medium-system.md#step-3-risk-management).

### A full worked example

The trebuchet shows the shape. For a complete threat model of an ordinary system, start to finish, with every flow walked and the worst routes sequenced in ATT&CK, see [Worked example 1: threat modelling a maintenance tracker](worked-example-threat-model.md).

## Legacy lane

> **Already in service?** This is where a legacy system spends most of its onboarding effort. Pull every assumption out of the old accreditation ("it's isolated", "the vendor patches it"), test each against the running system, and turn the broken or untestable ones into risks. Treatment options are wider and blunter than for new systems: fix, contain, accept until a date, or retire. Every acceptance gets an expiry date. See [The legacy lane](legacy-lane.md).

## Step 3 checkpoint

- Does every risk have a cause, an actor, an event and an impact?
- Does every risk have one named owner who knows it?
- Does every treated risk trace to specific controls and planned evidence?
- Can the SRO see each top risk, its residual level and the decision needed, on a page?
- Is the next review booked, with triggers for an earlier one?

If yes, you have a register that will survive contact with an auditor, a tester and a new DTSL. Next, we turn those risks into controls.
