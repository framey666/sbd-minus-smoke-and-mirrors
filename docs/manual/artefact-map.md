> **Unofficial. Not MOD or NCSC endorsed.** All examples are notional. Any resemblance to a real programme would be deeply alarming.

# The artefact map, or one source, many documents

Sooner or later, every programme meets the list. Before the assurance or approval board will look at you, it wants a set of mandatory artefacts: a security management plan, a business continuity and disaster recovery plan, an obsolescence plan, a through-life management plan, a threat model, a risk assessment, a risk register, an asset register, and usually a few more. The exact list varies by board and by programme. This one is from my experience, mostly on the supplier side of the table.

Each item on the list is reasonable on its own. The trouble is how they get written. A different person writes each one, from scratch, in its own template, at a different time. The asset register lists forty components, the obsolescence plan lists thirty-one, and the BC/DR plan mentions a server that was retired last spring. Nobody did anything wrong. Ten documents written separately will always disagree, and somebody then spends days finding out where.

Nobody designed it this way. Each artefact was added to the list for a good reason, by someone trying to close a real gap, and each came with its own template. What nobody was asked to do was join them up. That's what this page does.

## Think of it like this

A good kitchen doesn't make a different stock for every soup. It makes a few stocks well, and every dish draws from them. When the stock improves, every dish improves, and nobody has to remember to update the minestrone.

The board's artefacts are the dishes. Underneath them sit five stocks, and if you keep those right, the dishes nearly make themselves.

## The five sources

| Source | What's in it | Built in |
|---|---|---|
| Context and architecture | Purpose, boundary, components, interfaces, data flows, users and suppliers, with a diagram | The context statement in [Chapter 1](01-context.md) and the security architecture in [Chapter 4](04-define-controls.md), kept current in [Chapter 7](07-through-life.md) |
| Asset and component list | Every asset and component, its C, I and A impact, version, owner and support end date | [Chapter 3](03-risk-management.md), refreshed automatically in [Chapter 7](07-through-life.md) |
| Threat model | Attack routes, sequenced, against the architecture | [Chapter 3](03-risk-management.md) |
| Risk register | Risks, owners, scores, linked controls, dated acceptances | [Chapter 3](03-risk-management.md) onwards |
| Control set, with its evidence | Control statements, owners, test results, scores | [Chapters 4](04-define-controls.md), [6](06-assure-verify-test.md) and [8](08-measuring-it.md) |

The SMP from [Chapter 2](02-plan.md) sits over all five. It says how they're kept, by whom, and when they're reviewed. It isn't a sixth source, because it describes the method, not the system.

## The map

```mermaid
flowchart LR
    S1[Context and<br/>architecture] --> A3[BC/DR plan]
    S1 --> A6[DPIA]
    S2[Asset and<br/>component list] --> A1[Asset register]
    S2 --> A2[Obsolescence plan]
    S2 --> A5[Through-life<br/>management plan]
    S3[Threat<br/>model] --> A7[ITHC scope]
    S3 --> B1[Threat model,<br/>as it is]
    S4[Risk<br/>register] --> A4[Risk assessment]
    S4 --> B2[Risk register,<br/>as it is]
    S5[Control set<br/>and evidence] --> A8[Supplier security<br/>requirements]
    S5 --> A9[CAAT record]
    classDef src fill:#e8eaf6,stroke:#3f51b5,stroke-width:2px
    class S1,S2,S3,S4,S5 src
```

The picture shows each artefact's main source, with the sources on the left in blue. Most artefacts draw on two or three sources, so the table below gives the full recipe. The threat model and risk register are on the board's list too: they're sources, so they go to the board as they are.

## What each artefact is made from

| Artefact | Built mostly from | What's genuinely new in it | Good enough |
|---|---|---|---|
| Asset register | Asset and component list, as is | Nothing. It's a view, not a document | Generated from the list, dated, with impact ratings and owners |
| Obsolescence plan | Component support end dates, plus the risks that fall on each component when support ends | The decision for each: replace, contain or accept, and when | Every component with an end date inside the capability's life has a decision and a date |
| BC/DR plan | Data flows and dependencies, availability impacts, recovery controls and their test results | Recovery priorities and who does what on the day | Recovery objectives tied to availability impact, and the last time recovery was proven |
| Risk assessment | Threat model and register at a point in time, with the method from the SMP | A short narrative for the reader who wasn't there | A dated snapshot with a two-paragraph summary on top. Not a second register |
| Through-life management plan | Component list, control owners, the SMP's review cycle and through-life costs | Funding and who holds it after handover | Owners and money for everything that needs doing after go-live |
| DPIA | Data flows, personal data in the asset list, privacy risks from the register | The legal assessment: lawful basis, necessity, rights. That part is genuinely its own | Data flows match the architecture exactly |
| ITHC scope | Attack routes and top risks | Test objectives and the rules of engagement | Each objective traced to a named risk ([Chapter 6](06-assure-verify-test.md)) |
| Supplier security requirements | Control set rows held by the supplier | Contract wording | Each requirement measurable, each traceable to a control ([Chapter 5](05-supply-chain.md)) |
| CAAT record | Control set, evidence and scores | Nothing, if [Chapter 8](08-measuring-it.md) was followed | Scores with evidence links, and a gap list |

Two habits make this work. First, **every artefact cites its source and version**: "Components from the asset and component list, version 14, 2 June". When someone spots a mistake, it's fixed once, in the source, and every artefact that cites it is corrected at the next regeneration. Second, **where the board has its own template, fill it from the sources**. Don't fight the template. Put the source reference in each section, so a reviewer can see where the answer came from.

Some of this can be automated. Most of an asset register, an obsolescence table or a CAAT evidence list can be produced from the sources with a simple script or a spreadsheet query. [Worked example 2](worked-example-lenses.md) shows the idea for frameworks. The same move works for documents.

## The cost case

Here's the argument for the person holding the budget.

Writing each artefact separately costs three times. You pay to write it. You pay again to keep it in step with the others, every time something changes. And you pay a third time when the board finds the inconsistencies, and the programme slips while someone reconciles them. The third cost is the one nobody budgets for, and it's usually the biggest.

Drawing from five sources pays once, for the sources, plus a small amount per artefact for the genuinely new part.

> **Notional sums.** The numbers below are invented to show the method, not measured on any programme. Plug in your own.

| | Written separately | Drawn from five sources |
|---|---|---|
| First issue | 9 artefacts, about 5 days each: 45 days | 5 sources, about 6 days each, plus 1 day per artefact for the new part: 39 days |
| Each refresh for a board or annual review | About 2 days per artefact to update and reconcile: 18 days | Sources are kept current as part of normal work. About half a day per artefact to regenerate and check: 4.5 days |
| Over three reviews | 45 + 54 = 99 days | 39 + 13.5 = about 53 days |

The first issue costs about the same either way. The saving comes afterwards, and it grows every time the capability changes. On these invented numbers, it's over forty days across three reviews, and it gets bigger the longer the capability is in service.

What would you rather spend forty days on? The [trebuchet](06-assure-verify-test.md#trebuchet-corner) could buy a threat-led ITHC objective, a retest by the testers rather than "fixed, per engineer", and the rollback drill that [Chapter 8](08-measuring-it.md#trebuchet-corner) found missing, and still have days left over. Those are the things that change the residual risk. Another reconciled document doesn't.

That's the honest pitch to an SRO or a commercial lead: same documents for the board, fewer days to produce them, and the difference spent on finding out whether the security actually works.

## For suppliers

This page is mostly for you. Suppliers usually write most of the board's artefacts, often against a template per artefact and a deadline per gate. Agree the five sources with the customer at contract award, and agree that the board's artefacts will be generated from them and cite them. It saves you money on every review, and it makes disagreements about "what goes here, and how much detail is enough?" short, because the answer is: what the source says, at the level the good enough column asks for.

If the customer insists on their own template for every artefact, fill it from your sources anyway. They'll get what they asked for, and you'll still only maintain five things.

## The trap

The trap is building the map and then letting the sources go stale, so that every artefact is consistently wrong instead of inconsistently wrong. That's an improvement, but not much of one. The sources only stay true if they're kept as part of the work: the component list from the build pipeline, the register at every review, the control evidence from the tests. [Chapter 7](07-through-life.md) covers keeping them fresh.

The second trap is turning the map into a new mega-spreadsheet, with every artefact as a tab. Keep the sources small and separate, each with an owner. One version of the truth doesn't mean one file.

## Checkpoint

- Can you name the five sources, their owners and their current versions?
- Does every board artefact cite the source and version it was drawn from?
- When a component changes, how many documents does someone have to edit by hand? (Aim for one.)
- Have you counted the days the separate approach would cost, and said where the saved days will go?
