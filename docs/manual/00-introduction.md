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

The seven MOD steps are the "when, and in what order" layer. They walk a capability from first idea to living in service. (Officially these are MOD's seven *principles*. Calling them steps is a deliberate choice, and [I explain it below](#why-i-say-steps-when-mod-says-principles).)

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

MOD mandates SbD in JSP 440 Leaflet 5C, and told industry what it expects in Industry Security Notice (ISN) 2023/09, *Secure by Design Requirements*. The ISN is public, short and, honestly, not bad. This book helps with the bits the policy points at but doesn't walk through: how to do a threat assessment, what a risk register should say, and how to measure whether any of it is working.

### Why I say "steps" when MOD says "principles"

If you work in MOD, you know these as the seven Secure by Design principles. That's their official name, it's what the ISN calls them, and it's what most of your colleagues will keep saying. So when this book says "step 3", it may look like I've got it wrong.

I haven't. It's a conscious choice, and I've stuck to it all the way through. If it looks odd at first, bear with me.

The main reason is that I think they fit better as lifecycle stages. Read them in order: understand the context, plan the activities, manage the risk, define the controls, deal with the supply chain, assure and test, then look after it through life. That's a capability's life story, from first idea to disposal. A principle is something you believe in. These are things you do, and the ISN gives each one a list of what named roles must do.

The other reason is that the Cabinet Office has its own ten Secure by Design principles, for the whole of government. Two sets with the same name and different numbers is asking for trouble. Principle 5 is *build in detect and respond security* on one list and *engage and manage the supply chain* on the other.

So in this book:

| When I say | I mean | Official name |
|---|---|---|
| Principle 1 to 10 | The Cabinet Office's ten: what good looks like | Cabinet Office principles 1 to 10 |
| Step 1 to 7 | MOD's seven: what to do, and roughly when | MOD principles 1 to 7 |

"Step" doesn't mean you do it once and tick it off. Risk management never stops, and steps overlap and loop back, as the pictures above show. And when you're writing to MOD, or filling in something of theirs, use the official word: my step 4 is MOD's Principle 4. The numbers match, so nothing gets lost.

### Myth number one: "Are we SbD compliant?"

You can't be. Principles can't be complied with. They can be adopted, and you can show evidence that you have adopted them. Compliance needs something measurable to comply with: a standard such as Def Stan 05-138, a certification such as Cyber Essentials or ISO/IEC 27001, or a scheme such as Defence Cyber Certification.

So when someone asks "are we SbD compliant?", the honest answer is "we can show you how we've applied it, here's the evidence, and here's the risk that's left". That is a much better conversation anyway.

## How we got here (the short version)

Before SbD there was accreditation. An accreditor, working to the old CESG Information Assurance Standards (IS1 and IS2, for those of us with the scars), looked at your system, formally accepted the risk on behalf of the organisation and let you into service. It was clear who the gatekeeper was.

IS1 and IS2 went first: CESG deprecated them, and NCSC, which absorbed CESG when it opened on 3 October 2016, tells organisations to move away from static accreditation. MOD's own accreditation stopped when it launched SbD on 28 July 2023, though systems with a current accreditation could run to its expiry date.

In my experience, periodic re-accreditation had tended to turn into a last-minute document refresh. Designs went stale, risk was rarely measured in any real sense, and what was left looked a lot like a compliance exercise.

SbD moved the risk to the people who own the capability: SROs and capability owners, advised by DTSLs, with central assurance teams providing oversight. That's the right idea. The trouble is in the delivery. A fast-moving mandate landed on teams without much training or support, the official guidance is long, and central teams did what anyone would do with a big problem and not much time. They reached for Excel.

That's no criticism of the people involved, and things are improving (the move from spreadsheets to online tooling is one example). The book's job is to fill the gap with the simple steps that were missing.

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

People love arguing about control frameworks. NIST CSF or CAF? 800-53 or 05-138? It feels like the big decision. It isn't. What makes or breaks assurance is the lifecycle: knowing your context, owning your risks, tracing every control to a reason, testing what matters, and keeping it true in service. Do that well and almost any sensible framework will be satisfied. Do it badly and the best framework in the world just gives you a tidier list of things you haven't done.

So this book doesn't ask you to pick a winner. It keeps its own short set of evidence tests, hung on the seven MOD steps, in [Appendix A](appendix-a-evidence-tests.md). Each test is indexed to NIST CSF 2.0, because CSF is what MOD's own tracker, CAAT, is built on. CSF 1.1 and Def Stan 05-138 sit alongside as mapped columns, so a supplier and a delivery team are looking at the same evidence from different angles.

### Why CSF 2.0, when CAAT looks like 1.1?

If you've scored a CAAT assessment, you may notice that this book's CSF numbers don't match yours. As I write this in December 2026, CAAT's in-service questions still appear to be based on CSF 1.1. MOD's public guidance says "NIST CSF" without giving a version, and I've seen nothing to say when it might move to 2.0.

So using 2.0 was my call, not MOD's. You could call it arbitrary. I went with ordinary industry good practice: start on the current version, which NIST published in February 2024, not the one it replaced. I expect CAAT to catch up eventually. That's a hunch, not inside knowledge.

You don't lose anything by it. NIST says [the meaning of everything in 1.1 is still there in 2.0](https://www.nist.gov/cyberframework/faqs). The biggest visible change is a new Govern function, covering things like who owns the risk and how much of it they'll accept. Those are the questions SbD asks first anyway.

If you're filling in CAAT today:

- **Use the IDs CAAT gives you.** Don't renumber your assessment to match this book.
- **Find the matching tests by 1.1 ID.** They're in [tests-by-csf-1.1.csv](../files/lens-output/tests-by-csf-1.1.csv), and [Appendix A](appendix-a-evidence-tests.md) shows both versions side by side. The book writes 1.1 IDs with two digits, so CSF's DE.AE-2 is DE.AE-02 here.
- **Expect a few gaps.** Some tests have no 1.1 equivalent, mostly on governance. Keep that evidence anyway. You need it to run the risk, whether or not CAAT has a box for it.

If CAAT does move, the numbers on your evidence change. The evidence doesn't.

## The house rules

These are the author's own principles. They'll come up a lot.

**Map once, comply many.** Keep one set of evidence as the single version of the truth. NIST CSF, Def Stan 05-138, CAF, ISO/IEC 27001 and the rest are lenses you look through, not separate piles of work.

**If it's difficult, it won't get done.** Or it will be done once, badly, the night before the board. Security that is hard to follow gets worked around, so we design for the tired person on a Friday afternoon.

**Complexity is the enemy of the truth.** It also suits gatekeepers rather well. If you can't explain the risk position on one page, you probably don't understand it yet, and neither does anyone else.

**Spreadsheets are outputs, not masters.** Generate them when someone needs one. Don't live in them.

**Question the official story.** A crest on the cover tells you who issued it, not whether it works. This one gets its own section.

## Question the official story

> **The author's view.** Just because a department has issued something doesn't mean it has the answer. Guidance is written by busy people, against a deadline, with whatever they knew at the time. Some of it is excellent. Some of it doesn't survive contact with a real delivery team, and the people who find that out first are the ones using it. That's you. So say so.

Official advice does change. Regular forced password changes were a common rule in security policies until [government guidance advised against them](https://www.ncsc.gov.uk/blog-post/problems-forcing-regular-password-expiry) in 2015, because they made systems easier to attack, not harder. Accreditation was the official answer too, until it wasn't. Somebody had to say "this isn't working" first.

MOD agrees, in writing. [*The Good Operation*](https://www.gov.uk/government/publications/the-good-operation), its handbook on the lessons of the Iraq Inquiry, says of challenge: "This is not optional: it is your duty to invite and offer challenge in the interest of good decisions." It was written about military operations, but I can't see why a CAAT score should be harder to question than a campaign plan.

Challenge isn't the same as ignoring the rules. Until a rule changes, you follow it, or you get an exception from someone entitled to give one. Meanwhile:

1. **Say what isn't working**, with evidence. "This took nine days and changed no decision" beats "this is pointless".
2. **Go for the process, never the person.** They probably inherited it too.
3. **Bring something better**, even if it's rough. Try it on one small system and show the result.
4. **Expect the same back.** That includes this book. If I've got something wrong, [tell me](../about.md#corrections-and-contributions).

This matters more now than it used to. NCSC's 2025 assessment, [*Impact of AI on cyber threat from now to 2027*](https://www.ncsc.gov.uk/report/impact-ai-cyber-threat-now-2027), says the time between a vulnerability being disclosed and being exploited has shrunk to days, and that AI will almost certainly shrink it further. A process that runs on quarterly meetings and hand-typed spreadsheets can't keep up with that, however faithfully it's followed. You have to automate, and [Chapter 7](07-through-life.md#what-you-actually-do) says what. But question the process first. Automate a bad one and you just get the wrong answer faster.

We need bright, bold people who will look at something that doesn't work and build something that does. If that's you, please don't wait to be asked.

## Meet the case studies

Real examples are hard to publish and easy to misread, so this book uses three entirely fictional programmes. The comedy is in the wrapper. The control mechanics underneath are real.

| Size | Programme | Why it's here |
|---|---|---|
| Large | A solar-powered nanocarbon trebuchet | A big equipment programme with a long supply chain, operational technology and decades in service |
| Medium | A telepathic, witch-powered drone system | Novel technology, fuzzy boundaries, and some interesting questions about who is the user |
| Small | A satellite gateway that streams brass band music to the regimental mascot | A small IT system that still needs proportionate assurance, and a goat with opinions |

The trebuchet is our main thread, from a sketch on a whiteboard through its first few years in service. The other two pop up where they show something the trebuchet can't, and each gets its own page: the goat in [worked example 3](worked-example-small-system.md), and the drone in [worked example 5](worked-example-medium-system.md), which is the one to read if your system has AI in it.

Every example artefact is notional and labelled as such. Where anything might look like it came from somewhere it shouldn't, there's a note saying where it actually came from: a public source, or the author's imagination.

## How the book is laid out

One chapter per step, in order. Each has the same shape, so you can dip in:

| Section | What's in it |
|---|---|
| What the policy says | The official intent in a few lines. The paragraph-by-paragraph version is in [Appendix D](appendix-d-policy-notes.md) |
| Think of it like this | A plain analogy for what's really being asked |
| What you actually do | The activities, in order, and who does them |
| What you produce | The artefacts, and which other artefacts they feed |
| Good enough looks like | The level of detail that will satisfy a sensible reviewer |
| The trap | The most common way this step goes wrong |
| Trebuchet corner | The worked example for this step |
| Legacy lane | What changes if the capability was already in service |

After the steps come scoring CAAT ([Chapter 8](08-measuring-it.md)), [the artefact map](artefact-map.md) and [the legacy lane](legacy-lane.md), then the worked examples. The appendices are for looking things up, not reading through: tests, lenses, crosswalk, policy notes, supplier schemes and a quarterly review kit.

The lens scripts are deliberately plain: standard library only, no network calls, nothing clever. They're for engineers who want a tool, not developers who want a project.

## What this book isn't

It isn't official, and it isn't endorsed by MOD, NCSC or anyone else with a crest. Where it disagrees with policy, follow the policy and tell me. One of the two needs fixing, and I'd like to know which. It's a companion to JSP 440, Def Stan 05-138 and NCSC guidance, not a replacement. Where I cite a framework, I give the control ID and point you at the source rather than reproducing the text.

It contains nothing beyond what's publicly available. If something here looks familiar from a real programme, that's because the problems are common, not because I've seen your paperwork.

## A note on words

Secure by Design has a lot of overlapping vocabulary. In this book:

- **Principles** means the ten Cabinet Office principles
- **Steps** means the seven MOD lifecycle steps
- **Capability** means the thing being delivered, from a trebuchet to a goat's music service
- **Risk owner** means the person accountable for accepting the risk, usually the SRO

When a term has an official definition, the glossary gives it and says where it's from.

## Right then

Put the kettle on. We'll start where every capability should start, and where most of them actually start about eighteen months late: with context.
