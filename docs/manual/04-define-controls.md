> **Unofficial. Not MOD or NCSC endorsed.** All examples are notional. Any resemblance to a real programme would be deeply alarming.

# Chapter 4: Define security controls, or don't buy one of everything

This is the step most people think *is* security. Firewalls, encryption, multi-factor authentication, logging. The good stuff.

It's also the step where the most money gets wasted, because there's a catalogue. NIST SP 800-53 alone has over a thousand controls and enhancements. It's very tempting to take a baseline, paste it into a spreadsheet, and work down the rows writing "compliant" in the last column. Six months later you have four hundred rows, most of which nobody can connect to any risk, and a design that still has the hole the threat model found in Chapter 3.

The rule for this chapter is the one from the introduction: **no requirement, no threat, no control.** Every control you choose answers a risk from the register or a documented requirement. If it doesn't, it's decoration, and decoration costs money to build, test and maintain for twenty years.

## What the policy says

ISN 2023/09 covers step 4 in paragraphs 30 to 34, with design guidance in Annex A.

| ISN 2023/09 | What it asks for | Who |
|---|---|---|
| Para 30 | Context and security goals drive the security architecture and the choice of proportionate controls | All |
| Para 31 | Design to NCSC good design guidance (Annex A), and default to MOD-approved architectural patterns and standard tooling where they exist | Delivery Team Leader |
| Para 32 | Find and reuse existing processes, standards and technologies rather than duplicating effort | All |
| Para 33 | Choose controls that make compromise and disruption hard, detection easy, and impact small | Delivery Team Leader |
| Para 34 | Controls proportionate to the criticality of the capability and its data. Frameworks such as NIST SP 800-53 or the ISO/IEC 27000 series can be used to find options | All |

Annex A groups NCSC's design guidance under four goals, which are worth memorising because they're the whole of good security design in four lines:

1. **Make compromise difficult.** Treat external input as untrusted, reduce the attack surface, protect the management environment, make the right thing easy for users and administrators.
2. **Make detection easy.** Collect the right logs, keep data flows simple, know what normal looks like, keep monitoring independent of what it monitors.
3. **Make disruption difficult.** Design for resilience and load, and plan for third parties failing.
4. **Limit the impact.** Segment, remove what isn't needed, avoid management bypasses, make recovery easy.

Notice para 34's wording: the catalogues are where you *find options*. They aren't the list of things you must do.

The matching Cabinet Office principles are the technology ones: 4 (*design usable security controls*), 5 (*build in detect and respond security*), 6 (*design flexible architectures*), 7 (*minimise the attack surface*) and 8 (*defend in depth*). In NIST RMF terms this is the Select step, plus the common control identification from Prepare (task P-5).

## Think of it like this

You're doing the weekly shop. You have a list, written from the meals you're planning to cook. You don't walk round the supermarket putting one of everything in the trolley because it's in the shop.

The risk register is your meal plan. The control catalogue is the supermarket. The control set is your shopping list: what you actually need, for the meals you're actually making, with a few staples you always buy because the household needs them anyway.

And if your neighbour is already doing a big shop at the cash and carry, you ask them to pick up your rice. That's inheritance, and it's the cheapest control there is.

## What you actually do

```mermaid
flowchart TB
    subgraph ORG[Organisation and platforms]
        O1[Approved patterns,<br/>common services]
        O2[Evidence for<br/>inherited controls]
    end
    subgraph DTSL[DTSL]
        A1[Start from risks<br/>and requirements]
        A2[Pick baseline,<br/>then tailor]
        A3[Write testable<br/>control statements]
        A4[Re-score residual<br/>risk on paper]
    end
    subgraph ENG[Architect and supplier]
        B1[Security architecture<br/>and design]
        B2[Design review and<br/>threat model update]
    end
    subgraph SRO[SRO]
        C1[Review what's still<br/>outside appetite]
    end
    A1 --> A2
    O1 --> A2
    A2 --> B1
    B1 --> A3
    O2 --> A3
    A3 --> B2
    B2 --> A4
    A4 --> C1
    C1 --> OUT([Step 5: Supply chain])
```

### Step by step

**1. Start from the risks.** Take every risk the register says will be *treated*, plus any documented requirements (legal, contractual, policy). That's the demand. Everything you choose in this step should trace back to one or the other.

**2. Inherit before you invent.** Before designing anything, find out what you can inherit. MOD-approved patterns, standard tooling, shared platforms and enterprise services often come with controls already built and evidenced: identity, logging, boundary protection, patching for a standard build. Para 31 and para 32 both push you this way. So does NIST RMF, where common controls are identified at organisation level and inherited by systems.

For each inherited control, record three things: who provides it, what exactly it covers, and where the evidence lives. An inherited control without evidence is a hope, not a control. If you're on cloud, the provider's shared responsibility model and NCSC's Cloud Security Principles tell you which half of each control is yours.

**3. Pick a baseline, then tailor it.** A baseline is a sensible starting set for a given level of impact. Use the asset categorisation from Chapter 3 to pick a low, moderate or high starting point. Then tailor: remove controls that answer no risk or requirement for this capability, and add controls the risk register needs that the baseline doesn't have. Write one line for each tailoring decision. "Removed: spam protection. The trebuchet has no email." That line is worth more in a review than any number of "compliant" ticks.

Why bother? Because a baseline is written for an average system at a given impact level, and your capability isn't average. Applied untouched, it does two kinds of damage at once. It spends money on controls that answer nothing here, and it misses the controls your threat model actually found, because no generic list could know about them. Worse, some baseline settings are actively wrong for a particular context, and applying them anyway produces exactly the workarounds that principle 4 warns about. Tailoring isn't a way of doing less. It's how the baseline gets pointed at your risks. There's a worked tailoring record in [Trebuchet corner](#tailoring-the-trebuchets-baseline) below.

Each tailoring decision is one of five kinds:

| Decision | When | What you record |
|---|---|---|
| Keep | The control answers a risk or requirement as written | The risk or requirement |
| Inherit | It's kept, but a platform or provider already delivers it | Who provides it and where the evidence lives |
| Change the setting | The control is right, but its default setting is wrong here | The setting, why, and anything that makes up the difference |
| Strengthen | A risk needs more than the baseline asks | The risk, and the control statement that goes further |
| Remove | No risk or requirement needs it | One line of reason |

Plus **add**: controls the risk register needs that no baseline has at all.

**4. Design to the four goals.** Use the threat model's attack sequences from Chapter 3. For each serious route, ask where you can *prevent* it, where you can *detect* it, and how you'd *limit* the damage if both fail. Controls at more than one point on the route are defence in depth. One control at the end of the route is a single point of failure.

**5. Make it usable.** If a control is difficult, it won't get done, or it'll get worked around. A password policy that forces a change every thirty days produces passwords on sticky notes. A logging design that nobody can query produces logs nobody reads. Ask the people who'll operate the control whether they can actually live with it. That's Cabinet Office principle 4, and it's not optional.

**6. Write each control so it can be tested.** A control statement should say what the control is, where it sits, what it does to the risk, and what will prove it works:

> *[Control]* on *[component]*, so that *[effect on the risk]*. Evidence: *[what will prove it]*.

"Firmware is signed by the prime's release key and verified by the trebuchet's bootloader before installation, so that modified firmware cannot be installed. Evidence: integration test installing unsigned and tampered images; bootloader configuration record." Compare that with "Code signing: compliant". One of these can be tested in Chapter 6. The other can only be believed.

**7. Map to the index once.** Tag each control with its NIST CSF reference, and fill in the Def Stan 05-138 and CAAT columns where they apply. You map once, here, and every later framework question is answered by looking along the row.

**8. Re-score the residual risk on paper.** With the designed controls in place, what's left? This is the *design residual*. It's a forecast, not a fact: it becomes a fact when the evidence arrives in Chapter 6. Any risk still outside appetite goes to the SRO now, while the design can still change cheaply.

**9. Review the design.** Walk the threat model again against the actual design. New components, new data flows and new interfaces mean new attack routes. Feed them back into the register. This loop is normal. A design review that finds nothing new is either a very good design or a very quick review.

## How many controls?

Fewer than you think. For a large programme, a few dozen meaningful, testable, owned controls, each tracing to risks, is far more valuable than four hundred rows from a baseline. Many of those dozens will be inherited, which is good: someone else maintains them.

A useful sense check: could the DTSL explain, for every control, which risk it addresses and how you'd know it's working? If not, the control either needs a better statement or shouldn't be there.

## Cloud services: the NCSC Cloud Security Principles

If any part of your capability runs on a cloud service, NCSC's 14 Cloud Security Principles are the expected yardstick for it, and MOD teams will normally be asked how they've applied them.

| # | Principle | # | Principle |
|---|---|---|---|
| 1 | Data in transit protection | 8 | Supply chain security |
| 2 | Asset protection and resilience | 9 | Secure user management |
| 3 | Separation between customers | 10 | Identity and authentication |
| 4 | Governance framework | 11 | External interface protection |
| 5 | Operational security | 12 | Secure service administration |
| 6 | Personnel security | 13 | Audit information and alerting for customers |
| 7 | Secure development | 14 | Secure use of the service |

Like the Secure by Design principles, these are principles. You don't comply with them; you assess the service against each one, record how well its goal is met and on what evidence, and treat the gaps as risks. NCSC's own guidance says exactly that, and points out that its suggested implementations aren't the only valid ones.

The useful move in step 4 is to turn the 14 into a **shared responsibility table**. Each principle is held by the cloud provider, by you, or split between you, and the split depends on the service model. On infrastructure you hold most of it; on software as a service the provider holds most of it, but never principle 14. Secure *use* of the service, your configuration, your accounts, your data, is always yours. More cloud breaches come from that half than from the provider's.

For each principle, the table needs four things: who holds it, what the provider claims, what evidence backs the claim, and which of your controls cover your half. The provider's half is assessed in Chapter 5, using their evidence. Your half becomes controls in your control set, tested in Chapter 6 like any other. Either way, a principle nobody holds is a gap, and it goes on the risk register.

Many large providers publish a written response to the 14 principles. Use it as a starting point, not as evidence. A response is a claim; certifications, independent audit reports and your own testing are the evidence.

## What you produce

| Artefact | What it is | Feeds |
|---|---|---|
| Control set | Each control with its statement, owner, risks addressed, inherited or own, index reference and planned evidence | Build, Chapter 6 testing, CAAT, supplier requirements |
| Tailoring record | What was removed from or added to the baseline, and why, one line each | Reviews, audits, future changes |
| Inherited control register | Which controls come from which platform or provider, with evidence owner | Supplier and platform assurance in Chapter 5 |
| Cloud shared responsibility table | The 14 Cloud Security Principles, each with who holds it, the provider's claim, evidence and your covering controls | Supplier assessment in Chapter 5, testing in Chapter 6 |
| Security architecture | Diagrams and design showing where controls sit along the data flows and trust boundaries | Design review, ITHC scope, through-life change |
| Updated risk register | Controls linked to risks, with design residual scores | SRO decisions, Chapter 6 |

```mermaid
flowchart LR
    RR[Risk register] --> CS[Control set]
    REQ[Requirements] --> CS
    BL[Baseline] --> TR[Tailoring record] --> CS
    INH[Inherited controls] --> CS
    CS --> ARCH[Security architecture]
    CS --> TEST[Test plan, Chapter 6]
    CS --> SUP[Supplier requirements, Chapter 5]
    CS --> CAAT[CAAT evidence]
    ARCH --> RR
```

## Good enough looks like

| Field | Good enough | Not yet |
|---|---|---|
| Control statement | What, where, effect on risk, evidence, in one or two sentences | "Firewall", "Encryption", "Compliant" |
| Risks addressed | Specific risk IDs from the register | "General good practice" |
| Owner | A named person or team who runs it in service | Blank |
| Inherited or own | If inherited, the provider and where its evidence lives | "Provided by the platform" with no reference |
| Type | Prevent, detect or limit | Not considered |
| Index reference | NIST CSF reference, plus 05-138 and CAAT where they apply | Five frameworks in five spreadsheets |
| Planned evidence | The test, record or measurement that will show it works | "To be confirmed at test" |
| Tailoring | One line of reasoning for each control removed or added | No record, or "not applicable" with no reason |

## The trap

The catalogue dump. A baseline is pasted in whole, every row marked "compliant" or "not applicable", and the spreadsheet becomes the security design. Nobody can say which rows matter. The risks from Chapter 3 aren't visibly addressed, because they were never connected. The testers in Chapter 6 are handed four hundred rows and test the twenty they understand.

The second trap is gold-plating: controls added because they seem like good things, without a risk behind them. Every one of them has to be built, tested, operated and paid for, through life. A control that can't show what it mitigates or what value it adds is waste, however impressive it looks in a slide deck.

The third is the orphan control: designed, built, and owned by nobody in service. It'll work on the day of the test and quietly stop working eighteen months later, and nobody will notice, because nobody was looking.

## For suppliers

This is where your design gets scrutinised, so make it easy. For each control you provide, show where it sits in your design and what evidence you'll produce. If your platform provides controls the customer can inherit, say so, with evidence. That's a selling point, not a giveaway.

Don't claim controls you can't evidence. "Compliant" is a claim. A test result is evidence. If you're working to a Def Stan 05-138 profile, map your controls to it in the same table as the customer's CSF index, rather than producing a separate 05-138 workbook. One table, two columns, one version of the truth.

## A note on frameworks

Para 34 points to NIST SP 800-53 and the ISO/IEC 27000 series as places to find control options, and that's exactly the right way to use them: as catalogues to shop from, not lists to complete. The control set is indexed to NIST CSF, mostly in the Protect and Detect functions, with Def Stan 05-138 and CAAT as mapped columns. If CAAT settles on CSF 2.0, the index follows; the controls themselves don't change, because they were chosen for the risks, not for the framework.

## Trebuchet corner

> **Notional example.** The trebuchet, its design and its controls are entirely fictional, invented to show the mechanics.

Here are the trebuchet's controls for the three risks worked in Chapter 3, plus one tailoring decision.

| ID | Control statement | Risks | Type | Source | Planned evidence |
|---|---|---|---|---|---|
| C1 | Each firing solution is authenticated with a per-battery key on the radio link and rejected by the trebuchet if verification fails, so that injected or altered solutions are not acted on | R1 | Prevent | Own | Integration test with forged and altered messages |
| C2 | Targeting tablets are enrolled to a battery before issue, using the standard MOD tablet build, so that only known tablets hold battery keys | R1 | Prevent | Inherited: standard tablet build, plus own enrolment step | Enrolment records; tablet build assurance from platform owner |
| C3 | Rejected firing solutions raise an alert on the crew display and are logged for the battery commander, so that an injection attempt is noticed | R1 | Detect | Own | Test with forged message shows alert and log entry |
| C4 | Firmware is signed by the prime's release key and verified by the bootloader before installation, so that modified firmware cannot be installed | R2 | Prevent | Own, prime builds | Test with unsigned and tampered images |
| C5 | The prime's signing key is held in a hardware security module with two-person release, so that a single compromised account cannot sign firmware | R2 | Prevent | Supplier | Supplier assurance in Chapter 5 |
| C6 | Remote access on the solar controller is disabled at build and checked at acceptance, so that it cannot be used to disable charging | R3 | Prevent | Own | Acceptance configuration record |
| C7 | Each trebuchet holds the previous known-good firmware and can roll back on the crew's command, so that a bad update doesn't ground the battery | R2 | Limit | Own | Rollback test at integration |

### Tailoring the trebuchet's baseline

The trebuchet's integrity impact is as bad as it gets: a wrong firing solution is impact 5 in Chapter 3. Its confidentiality impact is modest, because a firing solution is stale within minutes. Rather than take the high baseline and pay for confidentiality controls nothing needs, the team starts from the NIST SP 800-53 moderate baseline and strengthens the integrity controls. Here's an extract of the tailoring record, one line per decision, with the risk register doing the deciding.

| Baseline control | Decision | Reason | Risk or requirement |
|---|---|---|---|
| SI-8 Spam protection | Remove | No email. If the trebuchet ever acquires email, someone has gone badly wrong | None |
| SC-18 Mobile code | Remove | No browser and no scripts. The only code it runs is signed firmware, covered by SI-7 below | None |
| SC-15 Collaborative computing devices | Remove | No cameras or microphones. It's a trebuchet | None |
| AC-11 Device lock | Change the setting | A fixed inactivity lock on the crew display would lock the crew out partway through a firing sequence, and crews would soon find a way to stop it locking at all. Instead: lock on crew change and when the unit is stowed, with the unit kept in the crew's custody | R1; Cabinet Office principle 4 |
| AC-17 Remote access | Strengthen | The baseline manages remote access. R3 needs none at all on the solar controller | R3, becomes C6 |
| SC-8 Transmission confidentiality and integrity | Strengthen | Generic link encryption isn't enough. Each firing solution must be authenticated per battery, and alerted on when it fails | R1, becomes C1 and C3 |
| SI-7 Software, firmware and information integrity | Strengthen | Firmware is verified by the bootloader, and the signing key is protected at the prime | R2, becomes C4 and C5 |
| AC-19 Access control for mobile devices | Inherit | The standard MOD tablet build already does this. The team adds only the enrolment step | R1, becomes C2 |
| CP-10 System recovery and reconstitution | Keep, made specific | Recovery means rolling back to the last known-good firmware, on the crew's command | R2, becomes C7 |
| AT-2 Literacy training and awareness | Keep | Crews need to know what a rejected-solution alert means and what to do about it | R1, supports C3 |

Notice how little of it is removal. Three rows came out. The rest stayed, but most of them changed: strengthened where the threat model found something specific, re-set where the default would have backfired, inherited where someone else already does it. The device lock is the one-size-fits-all problem in miniature. The baseline setting is sensible for an office desktop. On a crew display it would have been switched off within a week, and the record would still have said "compliant".

The rollback in C7 isn't in a typical baseline in this form at all. It's the "limit the impact" goal for R2, and it only exists because the team asked what happens when a bad update gets through anyway.

**Design residual.** R1 comes down to likelihood 1, within appetite once C1 to C3 are evidenced. R3 is within appetite once C6 is checked. R2 stays outside appetite on paper, because C5 depends on the prime, and nobody has looked at the prime's signing process yet. The colonel knows this in one sentence, and it sets the agenda for Chapter 5.

Seven controls, three risks, every one traceable and testable. The baseline will add more for the general hygiene of the control unit and maintenance laptop, many of them inherited from the standard builds. But these seven are the ones the threat model demanded, and they're the ones the testers will spend most of their time on.

### The trebuchet's cloud update service

The update service is the trebuchet's riskiest component (R2), so it gets the full 14-principle table. Three parties hold parts of it: the cloud provider runs the infrastructure, the prime runs the update service on top of it, and the delivery team holds MOD's side.

| # | Principle | Held by | Covered by, or the gap |
|---|---|---|---|
| 1 | Data in transit protection | Prime | Encrypted transport, plus C4: signed firmware means a tampered download fails anyway |
| 2 | Asset protection and resilience | Cloud provider and prime | Provider's UK region and certifications; prime's backups. Evidence in Chapter 5 |
| 3 | Separation between customers | Cloud provider | Provider's evidence. Prime's other customers share the platform, not the tenancy |
| 4 | Governance framework | Prime and cloud provider | Prime's ISMS certification; provider's published response. Chapter 5 |
| 5 | Operational security | Prime | Prime's vulnerability and incident management. Chapter 5 |
| 6 | Personnel security | Prime and cloud provider | Prime's vetting for staff with signing or admin access, tied to C5 |
| 7 | Secure development | Prime | Prime's development process for the update service. Chapter 5 |
| 8 | Supply chain security | Prime | The prime's own suppliers, including the cloud provider. Chapter 5 |
| 9 | Secure user management | Prime, with delivery team | Gap: nobody yet owns who at MOD can see fault logs. Added to the register as R4 |
| 10 | Identity and authentication | Prime | MFA for all admin and MOD user access |
| 11 | External interface protection | Prime | Update API exposed only to enrolled trebuchets; admin console not internet-facing |
| 12 | Secure service administration | Prime | C5's two-person signing, plus dedicated admin devices |
| 13 | Audit information and alerting | Prime, with delivery team | Prime sends signing and admin events to the delivery team monthly, and immediately on anomaly |
| 14 | Secure use of the service | Delivery team | MOD's own accounts and access configuration. Tested in Chapter 6 |

Two things jump out. Most of the table points at Chapter 5, which is right: the prime holds most of this service, and the delivery team's job is to check the prime's evidence, not to re-implement it. And cloud principle 9 found a gap nobody had spotted in the threat model: MOD fault-log access had no owner. That's now R4, and it's exactly why the table is worth doing.

### The goat, briefly

> **Notional example.** Fictional gateway, fictional goat.

The goat's gateway has three controls of its own: its own network segment (answering the one risk above appetite), the standard build's patching (inherited), and a certificate renewal reminder with a named owner. Everything else is inherited from the regiment's network. Three rows, all of which mean something.

## Legacy lane

> **Already in service?** Controls on a legacy system are mostly facts, not choices. Record what's actually there, as tested in the legacy lane's assumption work, not what the old design said would be there. Don't back-fill a control set for a design you can't change. Your step 4 is containment: the controls you can add *around* the system (segmentation, restricted access, independent monitoring, switching it off when not needed) to make up for the ones you can't add *inside* it. Write those as testable statements like any other control, and tie each one to the dated acceptance it supports. See [The legacy lane](legacy-lane.md).

## Step 4 checkpoint

- Does every control trace to a risk or a documented requirement?
- Have you inherited what you can, with evidence for each inherited control?
- Is every tailoring decision recorded, one line each?
- Where a baseline setting would be wrong for this capability, have you changed it and said why, rather than ticking it and working round it?
- Can every control be tested, with the evidence named?
- Does every control have an owner who'll run it in service?
- Does every cloud service have a 14-principle shared responsibility table, with no principle unheld?
- Has the SRO seen what's still outside appetite after design?

If yes, you have a design you can defend, test and operate. Next, the people who'll build it: the supply chain.
