> **Unofficial. Not MOD or NCSC endorsed.** All examples are notional. Any resemblance to a real programme would be deeply alarming.

# Introduction: so you've been handed Secure by Design

Congratulations. Somebody has decided you are now responsible for "doing Secure by Design" on a capability. You may be a Delivery Team Security Lead. You may be the supplier's assurance manager, wondering why the customer wants an obsolescence plan for a system that hasn't been built yet. You may be a Senior Responsible Owner who was told, quite cheerfully, that you now own the cyber risk, and then left alone in a room with it.

Either way, you have probably already been sent a link to some guidance, a spreadsheet with more columns than a Roman temple, and the name of someone who "did this on the last programme". That person has since moved on. Their handover note was a list of document names with a Y or N beside each one.

This book is for you.

## What this book is trying to do

The mission is simple: strip away the fluff and the "ooh, it's all very sensitive" gatekeeping, and show that security assurance is mostly a set of sensible, repeatable steps that a reasonable person can follow and explain.

None of it is magic. Very little of it is hush-hush. Most of it is the same five questions asked in a disciplined order:

1. What are we building, and what does it matter to?
2. What could realistically go wrong, and who would want it to?
3. What are we doing about it, and why that and not something else?
4. How do we know it actually works?
5. How do we know it still works next year?

If you can answer those clearly, with evidence, you are doing Secure by Design. If you can't, no quantity of spreadsheet will save you. (I have checked. I have built some very large ones.)

## Who it's for

| Reader | What you probably need from this book |
|---|---|
| Delivery Team Security Lead (DTSL) | A clear sequence of activities, what "good enough" looks like at each step, and words to use with your SRO |
| Supplier security or assurance manager | What the customer is really asking for, and how to produce one set of evidence that answers many requests |
| SRO or capability owner | How to understand and accept risk without a cyber degree, and how to tell a real "3" from a hopeful one |
| Anyone new to assurance | A map, some jokes, and permission to ask "why are we doing this?" |

It assumes you know roughly what a firewall is and that you have sat through at least one meeting where the word "compliance" was used as a threat. It doesn't assume you have read every policy end to end. Nobody has. That's rather the point.

## Secure by Design in one breath

Secure by Design (SbD) is the UK government's approach to building security into a capability from the start and keeping it there for life, rather than bolting it on at the end and hoping the inspector is in a good mood. MOD has used it across Defence since 28 July 2023.

There are two layers worth keeping in your head, and a lot of confusion comes from mixing them up.

The ten Cabinet Office principles are the "what good looks like" layer. Things like *create responsibility for cyber security risk*, *adopt a risk-driven approach* and *embed continuous assurance*. They are sensible, short and deliberately not prescriptive.

They aren't ten separate chores. Two of them, *create responsibility* and *adopt a risk-driven approach*, are the roots: someone owns the risk, and the risk drives everything else. The design principles hang off those. Continuous assurance wraps the lot and feeds what it finds back into the risk register, and every change goes back through an impact review.

[![How the ten Secure by Design principles fit together: governance roots, design principles below, secure change at the bottom, continuous assurance as a ring around everything](../assets/figures/sbd-ten-principles.svg){ .sbd-diagram loading=lazy }](../assets/figures/sbd-ten-principles.svg)

*Tap or click the picture to open it full size. Unofficial redraw, not MOD or NCSC endorsed.*

The seven MOD steps are the "when, and in what order" layer. They walk a capability from first idea to living in service:

```mermaid
flowchart LR
    N([New capability]) --> S1
    C([Change]) --> S2
    L([Legacy]) -.->|recover context,<br/>test old assumptions| S3
    S1[1 Context] --> S2[2 Plan] --> S3[3 Risk management]
    S3 --> S4[4 Define security controls] --> S5[5 Supply chain]
    S5 --> S6[6 Assure, verify, test] --> S7[7 Through-life]
    S7 -. assurance loop .-> S4
    S7 -. change .-> S2
```

Here's the same thing with the furniture in, showing what typically happens in each step, where CAAT (MOD's Cyber Activity and Assurance Tracker) and training fit, and the loops that keep it alive in service. Don't treat the boxes as a template; the chapters say what's actually needed.

[![The seven MOD Secure by Design steps as one flow, with example activities in each step, a training lane, a CAAT lane, the assurance loop and the change path](../assets/figures/sbd-seven-steps.svg){ .sbd-diagram loading=lazy }](../assets/figures/sbd-seven-steps.svg)

*Tap or click the picture to open it full size. Unofficial redraw, not MOD or NCSC endorsed.*

If you want to see which principle does its work in which step, [Appendix C](appendix-c-crosswalk.md) puts the two layers side by side.

MOD mandates SbD in JSP 440 Leaflet 5C, and told industry what it expects in Industry Security Notice (ISN) 2023/09, *Secure by Design Requirements*. The ISN is public, short and, honestly, not bad. Where this book helps is in the bits the policy points at but doesn't walk through: how to actually do a threat assessment, what a risk register should say, and how to measure whether any of it is working. Throughout the book you'll see a little device: *what the policy says*, followed by *but think of it like this*.

### Myth number one: "Are we SbD compliant?"

You can't be. Principles can't be complied with. They can be adopted, and you can show evidence that you have adopted them. Compliance needs something measurable to comply with: a standard such as Def Stan 05-138, a certification such as Cyber Essentials or ISO/IEC 27001, or a scheme such as Defence Cyber Certification.

So when someone asks "are we SbD compliant?", the honest answer is "we can show you how we've applied it, here's the evidence, and here's the risk that's left". That is a much better conversation anyway.

## How we got here (the short version)

Before SbD there was accreditation. An accreditor, working to the old CESG Information Assurance Standards (IS1 and IS2, for those of us with the scars), looked at your system, formally accepted the risk on behalf of the organisation and let you into service. It was clear who the gatekeeper was.

IS1 and IS2 went first. CESG formally deprecated them, and NCSC, which absorbed CESG when it opened on 3 October 2016, now treats them as legacy documents and tells organisations to move away from static accreditation. MOD's own accreditation lasted longer: it stopped when MOD launched SbD on 28 July 2023, and systems with a current accreditation were allowed to run to its expiry date.

It also had problems. In my experience, periodic re-accreditation tended to turn into a last-minute document refresh. Designs went stale. Risk was rarely measured in any real sense. Confidence drained away, and what was left looked a lot like a compliance exercise.

SbD moved the ownership of risk to the people who own the capability: SROs and capability owners, advised by DTSLs, with central assurance teams providing oversight. That is the right idea. People who understand the capability should own its risk.

The trouble is in the delivery. A fast-moving mandate landed on teams without much training or support, and the official guidance is long and not easily broken into simple steps. Central teams did what anyone would do with a big problem and not much time: they reached for the tool everyone already had. That tool was Excel.

None of this is a criticism of the people involved. They interpreted a hard brief under pressure, and things are improving (the move from spreadsheets to online tooling is one example). The book's job is to fill the gap with the simple steps that were missing.

## The smoke and the mirrors

Here is what tends to go wrong. You will recognise some of it.

| The smoke | What it hides | What we'll do instead |
|---|---|---|
| The mega-spreadsheet | No single version of the truth; stale the day it's saved; understood by one person | One canonical source of controls and evidence; spreadsheets as outputs only |
| "We're aiming for a 3" | A target nobody chose on purpose, scored without evidence | Evidence-anchored maturity tests and risk-based targets per control |
| The artefact avalanche | Ten documents restating the same facts slightly differently | An artefact map: one source feeds many outputs |
| The pen test scoped by the loudest voice | Testing what's familiar, not what's threatened | Test scope traced from the threat model and risk register |
| "Speak to the last guy" | Process held in people's heads | Process drawn as diagrams and swimlanes you can hand over |

Running through all of this is a simple rule. Every control should trace back to a documented requirement or a credible threat. No requirement, no threat, no control. A control that can't show what it mitigates, or what value it adds, is waste, however nice it looks on a slide.

## Which framework? Less important than you'd think

People love arguing about control frameworks. NIST CSF or CAF? 800-53 or 05-138? Version 1.1 or 2.0? It feels like the big decision. It isn't.

The thing that makes or breaks assurance is the lifecycle: knowing your context, owning your risks, tracing every control to a reason, testing what matters, and keeping it true in service. Do that well and almost any sensible framework will be satisfied. Do it badly and the best framework in the world just gives you a tidier list of things you haven't done.

So this book doesn't ask you to pick a winner. It keeps its own short set of evidence tests, hung on the seven MOD steps. Each test is indexed to NIST CSF, because that's what MOD's own assurance tracker, CAAT, uses, and suppliers end up answering to their MOD customer's view of the world. Def Stan 05-138 and CAAT are shown alongside as mapped columns, so a supplier working to 05-138 and a delivery team filling in CAAT are looking at the same evidence from different angles.

Which version of CSF? MOD material in circulation uses both 1.1 and 2.0, so the book indexes to 2.0, the current version, and shows 1.1 alongside. The full set is in *Appendix A: The evidence test set*.

## The house rules

These are the author's own principles. They'll come up a lot.

**Map once, comply many.** Keep one set of evidence as the single version of the truth. NIST CSF, Def Stan 05-138, CAF, ISO/IEC 27001 and the rest are lenses you look through, not separate piles of work.

**If it's difficult, it won't get done.** Or it will be done once, badly, the night before the board. Security that is hard to follow gets worked around, so we design for the tired person on a Friday afternoon.

**Complexity is the enemy of the truth.** It also suits gatekeepers rather well. If you can't explain the risk position on one page, you probably don't understand it yet, and neither does anyone else.

**Spreadsheets are outputs, not masters.** Generate them when someone needs one. Don't live in them.

## Meet the case studies

Real examples are hard to publish and easy to misread, so this book uses three entirely fictional programmes. The comedy is in the wrapper. The control mechanics underneath are real.

| Size | Programme | Why it's here |
|---|---|---|
| Large | A solar-powered nanocarbon trebuchet | A big equipment programme with a long supply chain, operational technology and decades in service |
| Medium | A telepathic, witch-powered drone system | Novel technology, fuzzy boundaries, and some interesting questions about who is the user |
| Small | A satellite gateway that streams brass band music to the regimental mascot | A small IT system that still needs proportionate assurance, and a goat with opinions |

The trebuchet is our main thread. We'll follow it from a sketch on a whiteboard, through threat assessment, risk register, controls, supply chain and testing, into service and through its first few years of review. The other two pop up where they show something the trebuchet can't, usually that proportionate means smaller, not absent. The goat also gets its own page, [worked example 3](worked-example-small-system.md), which walks its gateway through all seven steps in about six pages of artefacts. So does the drone, in [worked example 5](worked-example-medium-system.md), which is the one to read if your system has AI in it.

Every example artefact is notional and labelled as such. Where anything might look like it came from somewhere it shouldn't, there's a note explaining where it actually came from: a public source, or the author's imagination.

## How the book is laid out

The main part of the book follows the seven MOD steps in order, one chapter per step, starting with Chapter 1, Context. Each chapter has the same shape, so you can dip in:

| Section | What's in it |
|---|---|
| What the policy says | The official intent, briefly and fairly |
| Think of it like this | A plain analogy for what's really being asked |
| What you actually do | The activities, in order, and who does them |
| What you produce | The artefacts, and which other artefacts they feed |
| Good enough looks like | The level of detail that will satisfy a sensible reviewer |
| The trap | The most common way this step goes wrong |
| Trebuchet corner | The worked example for this step |

Each step chapter also ends with a short *legacy lane* box, for capabilities that were already in service before Secure by Design arrived. The full method for those is in its own chapter, *The legacy lane*, because onboarding an old system is a different job from building a new one.

Around that core you'll find:

- *The legacy lane*: bringing in-service systems into Secure by Design without it becoming a paperwork exercise
- A chapter on CAAT and maturity scoring that people can defend
- *Appendix A*: the evidence test set itself, generated from one data file
- *Appendix B*: lenses that show the same tests as CSF outcomes, as Def Stan 05-138 levels, and as gaps
- *Appendix C*: a crosswalk of the ten principles against the seven steps
- A glossary, references and a changelog

The lens scripts are deliberately plain: standard library only, no network calls, nothing clever. They are written for engineers who want a tool, not developers who want a project.

## What this book isn't

It isn't official. It isn't endorsed by MOD, NCSC or anyone else with a crest. Where it disagrees with policy, policy wins, and you should tell me so I can fix the book.

It isn't a replacement for JSP 440, Def Stan 05-138 or NCSC guidance. It's a companion that tries to make them easier to use. Where I cite a framework, I give the control ID and point you at the source rather than reproducing the text.

It contains nothing beyond what's publicly available, and nothing drawn from material that isn't. If something here looks familiar from a real programme, that's because the problems are common, not because I've seen your paperwork.

## A note on words

Secure by Design has a lot of overlapping vocabulary. In this book:

- **Principles** means the ten Cabinet Office principles
- **Steps** means the seven MOD lifecycle steps
- **Capability** means the thing being delivered, from a trebuchet to a goat's music service
- **Risk owner** means the person accountable for accepting the risk, usually the SRO

When a term has an official definition, the glossary gives it and says where it's from.

## Right then

Put the kettle on. We'll start where every capability should start, and where most of them actually start about eighteen months late: with context.
