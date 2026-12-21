> **Unofficial. Not MOD or NCSC endorsed.** All examples are notional. Any resemblance to a real programme would be deeply alarming.

# Chapter 2: Plan, or who's doing what, and who's paying?

Step 1 told you what you're protecting. Step 2 decides how the protecting will actually happen: who does it, how risk will be assessed and measured, when things get tested, and where the money comes from.

This is the step where good intentions meet the budget. It's also where most of the expensive mistakes are made, quietly, months before anyone notices. A penetration test that wasn't booked. A DTSL who was "appointed" but given two hours a week. A through-life support contract with no line for patching. None of these looks like a security failure on the day. All of them become one later.

The good news: planning is mostly about making a small number of decisions early and writing them down where people will find them.

## What the policy says

ISN 2023/09 covers step 2 in paragraphs 18 to 22. In summary:

| ISN 2023/09 | What it asks for | Who |
|---|---|---|
| Para 19a-b | Appoint and fund a DTSL, and a wider security team where needed | Delivery Team Leader |
| Para 19c-d | Set up the security activities, including assurance and testing, and a continuous risk assessment approach for the whole lifecycle | Delivery Team Leader |
| Para 19e-f | Identify good practice controls, architecture and design, and make sure stakeholders understand the security outcomes | Delivery Team Leader |
| Para 19g-h | Embed security in governance, funding, delivery and engineering through life, and make sure handover to service includes the cost of keeping it secure | Delivery Team Leader |
| Para 20 | Everyone on the project is suitably qualified and experienced | All |
| Para 21a | Define the security approach: a risk assessment method suited to the capability, and a control framework, such as NIST, suited to its scope | DTSL |
| Para 21b-c | Record all security risks in the capability risk register in terms the business can decide on, and make sure stakeholders know their part | DTSL |
| Para 22 | Plan and document the security approach, keep it current for life, and hand it to the Capability Owner before service | Delivery Team Leader |

Two things stand out. Para 19h puts through-life security cost on the table from the start, which is exactly where it belongs. And para 21a is the moment the control framework gets chosen, after the context is known, not before.

The matching Cabinet Office principles are 1 (*create responsibility for cyber security risk*), 3 (*adopt a risk-driven approach*) and 9 (*embed continuous assurance*). In NIST RMF terms, this is the rest of the Prepare step, especially the risk management roles and strategy tasks P-1 and P-2, and the continuous monitoring strategy in P-7.

## Think of it like this

You're having an extension built. Before anyone digs a hole you need a builder, an architect, a budget, and the building control inspections booked in at the right stages. You also want to know who fixes the roof when it leaks in five years, and whether that's in the price.

Nobody books the building inspector the week before moving in and expects a smooth ride. Yet that is roughly how many programmes approach their IT Health Check.

The security management plan is your build schedule with the inspections already in the diary.

## What you actually do

```mermaid
flowchart TB
    subgraph DTL[Delivery Team Leader]
        A1[Appoint and fund<br/>DTSL and team]
        A2[Put security in gates,<br/>budget and backlog]
        A3[Agree through-life<br/>cost line]
    end
    subgraph DTSL[DTSL]
        B1[Choose risk method<br/>and control index]
        B2[Plan assurance<br/>and testing]
        B3[Write the SMP]
    end
    subgraph SRO[SRO]
        C1[Agree approach<br/>and sign SMP]
    end
    subgraph COM[Commercial and supplier]
        D1[Security requirements<br/>into contract]
        D2[Supplier security plan<br/>aligned to SMP]
    end
    A1 --> B1
    B1 --> B2
    B2 --> B3
    A2 --> B3
    A3 --> B3
    B1 --> D1
    D1 --> D2
    D2 --> B3
    B3 --> C1
    C1 --> OUT([Step 3: Risk management])
```

### The activities, one at a time

**Appoint a real DTSL.** A named person with the time to do the job and the experience to do it well. Para 20 says "suitably qualified and experienced", and it means it. If your DTSL is covering four programmes on a part-time basis, write that down as a risk, because it is one.

**Choose the risk method.** Pick one way of assessing risk and stick to it for the life of the capability. For most programmes a simple, well-defined likelihood and impact scale, tied to the risk appetite from step 1, is plenty. Chapter 3 shows one. If a capability is complex or high-threat, you may need something more structured, such as the approach in NIST SP 800-30 Rev 1. Fancier isn't better. Consistent is better.

**Choose the control index.** Para 21a asks for a control framework "such as NIST". As the introduction explains, this book indexes everything to NIST CSF, because that's what CAAT uses, and shows Def Stan 05-138 alongside for suppliers. Write down which framework you're using, which version, and why. That one sentence will save an argument at every review.

Alongside the index, name the NCSC guidance the capability will be assessed against. For most programmes that means NCSC's secure design guidance, and the 14 Cloud Security Principles for any cloud service in the boundary. Naming them in the plan means nobody discovers at the acceptance gate that a cloud service was never assessed.

**Plan assurance and testing now.** Decide what will be tested, roughly when, by whom, and how you'll know it passed. If you need an IT Health Check from a CHECK provider or a specialist military unit, get in the queue early. Demand outstrips supply, and the diary fills up months ahead. Chapter 6 covers scoping the test from the threat model; here you just need the slot and the budget.

**Embed security in governance.** Security should appear in the programme's gate criteria, its risk reviews, its engineering backlog and its budget. If the only place security appears is a separate document the engineers have never opened, it isn't embedded. It's attached.

**Cost the through-life bit.** Patching, monitoring, vulnerability management, re-testing, certificate renewals, licence renewals, the DTSL's successor. Para 19h asks for it at handover, but you can only hand over a cost you planned for. Get a line in the budget now, even a rough one.

**Plan the people.** Who needs what training to play their part, from the SRO to the operators? A short training needs analysis is enough: role, what they need to know, how they'll learn it.

**Plan the handover.** Para 22 says the security approach transfers to the Capability Owner before service. Decide now what that handover looks like, so the last DTSL isn't the only copy of it.

## What you produce

| Artefact | What it is | Feeds |
|---|---|---|
| Security management plan (SMP) | The security approach on a few pages: roles, risk method, control index, assurance and test plan, governance, through-life cost, handover | Every later step; transfers to the Capability Owner |
| Assurance and test plan | What will be tested, when, by whom, and the pass criteria. Can live inside the SMP | Chapter 6 testing, ITHC booking, supplier contract |
| Training needs analysis | Roles, what each needs to know, how they'll get it | Delivery plan, through-life support |
| Contract security requirements | Measurable security obligations for suppliers | Supplier security plan, Chapter 5 |

```mermaid
flowchart LR
    CS[Context statement<br/>from step 1] --> SMP[Security management plan]
    RA[Risk appetite] --> SMP
    SMP --> ATP[Assurance and test plan]
    SMP --> TNA[Training needs]
    SMP --> CR[Contract security<br/>requirements]
    SMP --> RR[Risk register method]
    ATP --> ITHC[ITHC booking]
    CR --> SSP[Supplier security plan]
    SMP --> HO[Handover to<br/>Capability Owner]
```

The SMP will also list the artefacts your assurance or approval board requires. Plan them as views of a few sources, not as separate documents: [the artefact map](artefact-map.md) shows how, and why it's cheaper.

On many programmes the SMP is the document everyone has and nobody reads. It runs to eighty pages, half of them copied from policy, and it says very little that's specific to the capability. The fix isn't a better template. It's a shorter one.

## Good enough looks like

| SMP section | Good enough | Not yet |
|---|---|---|
| Roles | Named people, their time commitment, and who covers absence | Job titles and "TBC" |
| Risk method | Defined scales for likelihood and impact, tied to the appetite, with examples | "Risks will be assessed using a 5x5 matrix" |
| Control index | Framework, version and why, plus any mapped standards the contract requires | "NIST" |
| Guidance applied | The NCSC guidance the capability is assessed against, including the Cloud Security Principles for each cloud service | Not stated, so discovered at the gate |
| Assurance and testing | What, when, who, pass criteria, and the ITHC slot booked or requested | "Penetration testing will be carried out prior to go-live" |
| Governance | Which gates include security criteria, and what those criteria are | "Security will be considered throughout" |
| Through-life cost | A budget line with the main items listed, even if rough | Nothing, or "to be confirmed by Capability Owner" |
| Handover | What transfers, to whom, and when | Silence |
| Review | When the SMP itself gets reviewed, and what triggers an early review | No date |

If the SMP is more than about ten pages for a large programme, ask what each extra page is for. If the answer is "the template had a section for it", delete the section.

## The trap

The commonest trap in step 2 is planning the paperwork instead of the work.

It looks like this. The SMP lists every artefact the programme will produce, with a target date for each. A tracker records whether each document exists. The tracker goes green. Nobody has planned what the artefacts are for, who will use them, or what decisions they inform. At the end, the programme has a complete set of documents and no clear view of its risk.

The second trap is the unbooked test. The plan says "ITHC before go-live". Nobody books it. Six weeks before go-live, someone calls round the CHECK providers and finds the earliest slot is in four months. Go-live slips, or worse, the test gets squeezed into whatever scope fits the gap.

Plan the decisions, not the documents. Book the test.

## For suppliers

If you're the supplier, you'll probably be asked for your own security plan. Make it fit inside the customer's SMP rather than sit next to it. Use their risk method and their control index where you can, or show the mapping where you can't. Two plans with two risk scales and two frameworks means two sets of evidence and a lot of translation later.

This is also the moment to push for measurable contract requirements. "The supplier shall follow good practice" is a dispute waiting to happen. "Critical patches applied within 14 days, shown by monthly scan reports" is a requirement you can actually meet and prove. Chapter 5 goes further.

## A note on frameworks

Para 21a puts the framework choice here, and that's the right place. The choice matters less than making it once, writing it down, and mapping everything else to it.

Step 2 lines up with NIST CSF's governance outcomes (the Govern function in CSF 2.0, parts of Identify in CSF 1.1). For suppliers, the contract normally sets which Def Stan 05-138 profile applies, and that profile becomes a mapped column against the same evidence.

## Trebuchet corner

> **Notional example.** The solar-powered nanocarbon trebuchet is entirely fictional. Its roles, numbers and dates are invented to show the mechanics.

The trebuchet's SMP, summarised on a page:

| Section | Trebuchet programme (notional) |
|---|---|
| Roles | DTSL named, 0.6 of a post, covered by the team's deputy DTSL for absence. Security architect from the prime, 0.5. SRO: the busy colonel, 30 minutes a month plus quarterly reviews |
| Risk method | Five-point likelihood and impact scales with written definitions and a trebuchet example for each level. Scores above the appetite line go to the SRO |
| Control index | NIST CSF, version to be confirmed with the CAAT owner. Prime's contract requires a Def Stan 05-138 profile, mapped as a column. NCSC secure design guidance applies throughout, and the Cloud Security Principles apply to the prime's firmware update service |
| Assurance and testing | Threat model review at design. Firmware signing tested at integration. ITHC by a CHECK provider, slot requested for month 14 with a fallback in month 16. Retest of high findings included in the price |
| Governance | Security criteria in the design review and the acceptance gate. Security items in the engineering backlog, not a separate list |
| Through-life cost | Annual line for firmware updates, vulnerability scanning, an annual ITHC and 0.3 of a DTSL in service |
| Handover | SMP, risk register and test history transfer to the Capability Owner at acceptance, with a half-day walkthrough |
| Review | Every six months, and on any change to the boundary or supplier |

Two decisions here are worth pointing out.

The ITHC slot is requested in month one for month fourteen. That isn't keenness. It's the only way to get one.

And the through-life line exists before the trebuchet does. When the programme hands over, the Capability Owner gets a capability and the money to keep it secure, rather than a capability and a surprise.

### The goat, briefly

> **Notional example.** Still fictional. Still a goat.

The goat's music gateway has a plan of half a page: who looks after it, which risk scale is used (the same as the regiment's other small systems), a vulnerability scan every quarter, and a named person to renew the satellite service certificate before it expires. That last item is the one that would actually cause an outage, so it gets a name and a date.

## Legacy lane

> **Already in service?** Most of the plan was made years ago, so don't write a new one from scratch. Plan the onboarding instead: where the system sits on the command's triage list, who will test the old assumptions, what containment might cost, and how long the system has left. Size the effort to the remaining life, not the whole life. See [The legacy lane](legacy-lane.md).

## Step 2 checkpoint

- Is there a named DTSL with enough time to do the job?
- Are the risk method and control index written down, with versions?
- Is the testing planned, and the ITHC slot requested?
- Is there a through-life cost line in the budget?
- Has the SRO signed the SMP, and does it fit on a few pages?

If yes, you have a plan that can actually be followed. Next, the bit everyone thinks they've already done: risk.
