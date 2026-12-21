> **Unofficial. Not MOD or NCSC endorsed.** All examples are notional. Any resemblance to a real programme would be deeply alarming.

# Chapter 1: Context, or what on earth are we building?

An awful lot of security failures start the same way. Someone protected the wrong thing, or the right thing in the wrong place, or the right thing in the right place against an attacker who had no interest in it whatsoever.

Step 1 exists to stop that. Before anyone talks about controls, firewalls or which framework to use, you write down what the capability is for, what it touches, who runs it, and how much risk the organisation is prepared to live with. That's it. It is the least glamorous step and the one that every later step quietly depends on.

It is also the step most often skipped, because on day one there is "nothing to secure yet". There is, though. There's a purpose, some data, some users and a budget, and those are what attackers care about.

## What the policy says

MOD mandates Secure by Design in JSP 440 Leaflet 5C. The public, industry-facing version of the same expectations is Industry Security Notice 2023/09, *Secure by Design Requirements*, and it is unusually specific about step 1. In summary:

| ISN 2023/09 | What it asks for | Who |
|---|---|---|
| Para 14 | A clearly documented context, purpose and mode of operation, handed to the Delivery Team Leader | Capability Sponsor |
| Para 14a-g | At minimum: what the capability is used for, risk appetite, high-level risks, who operates and supports it, how MOD data is accessed, stored and processed, the role of suppliers, and how it works end to end with its interdependencies | Capability Sponsor |
| Para 15 | An initial cyber security risk assessment, used by the Delivery Team Leader to plan security activity | Capability Sponsor |
| Para 16 | A defined and published risk appetite, derived from MOD's risk appetite statements | SRO |
| Para 17 | The capability registered with CyDR (the Directorate of Cyber Defence and Risk, in Defence Digital) | DTSL |

Check GOV.UK for any later notice before you rely on paragraph numbers. Policy moves; this book will lag it.

The matching Cabinet Office principles are 1 (*create responsibility for cyber security risk*) and 3 (*adopt a risk-driven approach*). If you know NIST's Risk Management Framework, step 1 is most of the Prepare step in SP 800-37 Rev 2, particularly tasks P-9 to P-14 and P-18.

## Think of it like this

You're about to insure your house. Before the insurer talks about locks, they want to know what's in it, who lives there, who has a key, whether you run a business from the spare room, and how big an excess you can stomach.

Nobody finds those questions exciting. But get them wrong and everything after is wrong too: you buy a safe for the jewellery you don't own, and leave the shed full of power tools open to the street.

The context statement is that conversation, written down. The risk appetite is the excess.

## What you actually do

Step 1 is short if you let it be. On a large programme it might take a few weeks of elapsed time. On a small one, an afternoon and a decent cup of tea.

```mermaid
flowchart TB
    subgraph SP[Capability Sponsor]
        A1[Write purpose and<br/>mode of operation]
        A4[Initial cyber<br/>risk assessment]
    end
    subgraph SRO[SRO]
        B1[Set and publish<br/>risk appetite]
        B2[Confirm risk owners]
    end
    subgraph DTSL[DTSL]
        C1[Draw the boundary<br/>and data flows]
        C2[Register with CyDR<br/>and start CAAT record]
    end
    subgraph SUP[Supplier, if known]
        D1[Describe their part<br/>and their own suppliers]
    end
    A1 --> C1
    A1 --> B1
    D1 --> C1
    C1 --> A4
    B1 --> A4
    A4 --> B2
    A4 --> C2
    C2 --> OUT([Step 2: Plan])
    B2 --> OUT
```

Three things to notice.

First, it's not one person's job. The sponsor owns the purpose, the SRO owns the appetite, and the DTSL turns both into something an engineer can use. The DTSL often ends up holding the pen for all of it. That's fine, as long as the sponsor and SRO actually read and agree what was written in their name.

Second, things happen in parallel. You don't need a finished boundary diagram to start talking about risk appetite.

Third, suppliers belong here if they exist yet. On many programmes the supplier knows more about how the thing will actually work than anyone in the delivery team. Asking them early is cheaper than discovering it at test.

### The activities, one at a time

**Write down the purpose.** One paragraph. What does the capability do, for whom, and what happens to the mission if it stops, lies or leaks? If you can't say this in plain English, stop here. Nothing else will make sense.

**Draw the boundary.** What's in, what's out, and what crosses the line. A single diagram showing users, components, external services, data flows and who operates each piece. It doesn't need to be pretty. It needs to be right, and it needs a date on it.

Mark any cloud service inside the boundary, with its service model (infrastructure, platform or software as a service) and who provides it. Each one brings NCSC's Cloud Security Principles into play, and the service model decides which half of them is yours. Chapter 4 shows how to split them.

**List the data.** What information the capability creates, receives, stores and sends, and roughly how much each would hurt if it were lost, changed or exposed. This is the start of your asset register, so don't overdo it: categories, not every field.

**Name the people.** Sponsor, SRO, DTL, DTSL, operators, support, suppliers. Names, not job titles. Roles change; the record of who held them should survive.

**Set the risk appetite.** This is the SRO's call, informed by MOD's own appetite statements. It's the answer to "how much are we prepared to lose, and of what, to get this capability into service on time and on budget?" More on this below, because it's where most step 1 work goes soft.

**Do the initial risk assessment.** High-level, a page or two. The handful of things that would really hurt, who might cause them, and a first guess at how likely they are. It will be wrong in places. That's allowed. Step 3 is where it grows up.

**Register and start tracking.** Register with CyDR and open the capability's CAAT record, so that it exists centrally from day one rather than appearing, fully formed and slightly suspicious, just before go-live.

## What you produce

| Artefact | What it is | Feeds |
|---|---|---|
| Context statement | Purpose, boundary, data, people, suppliers, interdependencies. Covers ISN 2023/09 para 14a-g in one place | Threat assessment, SMP, asset register, supplier requirements, CAAT |
| Risk appetite statement | The SRO's tolerance, per type of harm, in plain words | Risk register scoring, control targets, risk acceptance at step 6 |
| Initial risk assessment | The top risks, roughly scored | Threat assessment and risk register at step 3, security plan at step 2 |
| Registration record | CyDR registration and CAAT record | Central oversight, quarterly reviews at step 7 |

Notice how short that list is. On many programmes, step 1 produces five separate documents that each restate the purpose, the boundary and the roles slightly differently. Then someone has to keep five documents in step for the next twenty years. They won't.

One context statement, owned and dated, that everything else points to. Map once, comply many.

```mermaid
flowchart LR
    CS[Context statement] --> TA[Threat assessment]
    CS --> AR[Asset register]
    CS --> SMP[Security management plan]
    CS --> SR[Supplier requirements]
    CS --> CAAT[CAAT record]
    RA[Risk appetite] --> RR[Risk register]
    IRA[Initial risk assessment] --> TA
    IRA --> RR
    TA --> RR
```

## Good enough looks like

Here's the level of detail that would satisfy a sensible reviewer at step 1. More isn't better. More is usually just older.

| Field | Good enough | Not yet |
|---|---|---|
| Purpose | One paragraph a non-specialist understands, with the impact of loss stated | Copied from the business case, full of acronyms |
| Boundary | One dated diagram showing components, users, external links and data flows | "See architecture pack", 140 pages, version unknown |
| Data | Categories of information with a rough confidentiality, integrity and availability impact for each | Every database field, or nothing at all |
| People | Named holders of each role, with a date | Job titles only, or "TBC" |
| Suppliers | Who supplies what, and whether they hold or process MOD data | "Industry partners" |
| Interdependencies | The services this relies on and the services that rely on it | Silence |
| Risk appetite | Stated per type of harm, with an example of something that would be outside it | "Low" |
| Initial risks | Five to ten risks, each with a cause, an effect and an owner | Fifty generic risks from a template |

A quick test for the whole set: could a DTSL who joins next year read it in thirty minutes and explain the capability back to you? If they'd need to phone the last person, it isn't finished.

## Risk appetite that actually means something

"Our risk appetite is low" is the most common appetite statement in government, and close to the least useful. Low for what? Confidentiality of personnel records, or availability of the coffee machine booking system?

A usable appetite statement does three things:

1. **It splits by harm.** Loss of confidentiality, integrity and availability usually deserve different answers. A training system might tolerate a day's outage but no data leak at all.
2. **It gives an example.** "We would not accept a credible risk of operational data being altered without detection." An example is worth a page of adjectives.
3. **It says who can accept what.** Which level of risk the SRO can accept, and which must go higher. That saves a very awkward meeting at step 6.

Chapter 8 uses the appetite to set targets for each control area, rather than aiming everywhere for the same number. That's how we get rid of "3 feels safe" without anyone losing face.

## The trap

The commonest way step 1 goes wrong: the context statement gets written last.

The programme rushes into design because design feels like progress. Months later someone asks for the context statement, and the DTSL writes it backwards from the design that already exists. It describes what was built rather than what was needed, so it can't challenge anything. Every risk the design missed is missing from the context too, and the paperwork looks beautifully consistent.

The second trap is the opposite: the context statement as a novel. Forty pages of boilerplate, which nobody updates, which slowly diverges from reality, and which everybody cites and nobody reads.

Short, early, dated and owned. Then keep it alive.

## For suppliers

If you're on the supplier side, you may not be asked for any of this directly. Offer it anyway.

You probably know the real boundary, the real data flows and the real fourth-party dependencies better than the delivery team does. A supplier who turns up with a clear one-page description of their part, what MOD data they'll touch and who their own suppliers are, makes the customer's step 1 better and their own step 5 much easier. It also sets the tone for the rest of the relationship: evidence first, not "trust us".

## A note on frameworks

You'll notice we've got all the way through step 1 without picking a control framework. That's deliberate. ISN 2023/09 places the choice of control framework in step 2, alongside the risk method, and that's the right place for it. You can't sensibly choose how to measure controls until you know what you're protecting.

For the record, step 1 activities line up with NIST CSF's Govern and Identify functions (CSF 2.0) or Identify (CSF 1.1), and with the governance and asset parts of Def Stan 05-138. The book's lens scripts will show the exact mappings. None of them changes what you actually have to do.

## Trebuchet corner

> **Notional example.** The solar-powered nanocarbon trebuchet is entirely fictional. Its numbers, roles and risks are invented to show the mechanics, not drawn from any real programme.

Here's the trebuchet's context statement, as it might look at the end of step 1. It fits on one page, which is the point.

| Field | Trebuchet programme (notional) |
|---|---|
| Purpose | Deliver a solar-powered nanocarbon trebuchet able to place a 50 kg payload within 2 m at 400 m, deployable by a crew of four. If it fails, the crew falls back to the old wooden one, which is slower and frightens the horses |
| Mode of operation | Fielded in batteries of three. A targeting tablet sends firing solutions to each trebuchet over a short-range radio link. Solar panels charge the winding motor; firing is mechanical |
| Boundary | Trebuchet control unit, targeting tablet, radio link, maintenance laptop, and the supplier's cloud service for firmware updates and fault logs |
| Data | Firing solutions (integrity high, confidentiality medium); maintenance and fault logs (integrity medium); firmware (integrity high); crew rosters (confidentiality medium, personal data) |
| People | Sponsor: Head of Medieval Capability. SRO: a colonel who also owns three other programmes. DTL and DTSL named. Operators: battery crews. Support: supplier field team |
| Suppliers | Prime builds the frame and control unit; a subcontractor supplies the solar controller; the prime's cloud provider hosts firmware updates. The prime holds MOD fault logs |
| Interdependencies | Relies on the supplier's update service and a standard MOD tablet build. Nothing yet relies on it, though Logistics would like its fault data |
| Risk appetite | No tolerance for undetected changes to firing solutions or firmware. Moderate tolerance for loss of fault logs. A day's loss of the update service is acceptable; a week isn't |

And the initial risk assessment, in five lines:

| Risk | Owner | First guess |
|---|---|---|
| Firing solution altered in transit, payload lands on own side | SRO | High impact, likelihood unknown: needs threat assessment |
| Malicious firmware pushed through the supplier's update service | SRO, with prime | High impact, medium likelihood |
| Solar controller from subcontractor has an undisclosed remote access feature | DTL | High impact, unknown likelihood: supply chain question for step 5 |
| Fault logs leak and reveal battery locations | SRO | Medium impact, medium likelihood |
| Crew roster data mishandled by supplier | DTL | Medium impact, low likelihood: DPIA needed |

Already you can see the shape of the rest of the programme. The firing solution and firmware integrity risks will drive most of the controls. The subcontractor's solar controller is a supply chain problem. The cloud update service is where the trebuchet stops being a medieval siege engine and becomes an IT system, which is usually where the surprises live.

The colonel, who is double-hatted and busy, has read it, agreed the appetite, and signed it. That signature matters more than anything else on the page.

### The goat, briefly

> **Notional example.** The regimental mascot's music gateway is fictional, as is the goat.

The small case study shows how far step 1 scales down. The satellite gateway that streams brass band music to the regimental mascot has a context statement of six lines, a boundary diagram with four boxes, and a risk appetite of "the goat must not be exposed to anything other than brass band music". Its only interesting risk is that the gateway sits on a network with other things on it. That's the whole of step 1, done in an afternoon, and it's still worth doing, because the network is the bit that matters.

### The drone, briefly

> **Notional example.** The drone squadron, its witch and her supplier are entirely fictional. No broomsticks were harmed.

The medium case study is a squadron of surveillance drones flown by telepathic link from a contracted witch, who works for a two-person firm and flies from her cottage. Try drawing that boundary. There's no network cable to follow, the operator isn't MOD staff, and the "link" has no specification at all.

When you can't draw the inside of something, draw what goes in and out of it. The delivery team put the drones, the ground station that records what the witch relays, and the tasking system inside the boundary. The witch went outside it, as a supplier delivering a service, which sends her straight to Chapter 5. The telepathic link became an interface with unknown properties, written down as an assumption to test, not quietly ignored.

The other question was who the user is. Not the witch: she's an operator. The user is the commander who tasks the drones and acts on what they see. That changed the risk appetite: the harm that matters is a commander acting on false pictures, not a drone falling out of the sky. [Worked example 5](worked-example-medium-system.md) takes the drone through all seven steps.

## Legacy lane

> **Already in service?** You still need a context statement, but you recover it rather than write it. Start from the old accreditation pack or support contract and correct it against the system as it runs today. Draw the boundary as it is, not as it was accredited. Add two fields a new system doesn't need: the out-of-service date with how confident you are in it, and who actually knows how the thing works. See [The legacy lane](legacy-lane.md).

## Step 1 checkpoint

Before you move to step 2, you should be able to answer yes to all of these:

- Is there a one-page context statement, dated, that the sponsor has agreed?
- Is there a risk appetite the SRO has set, split by type of harm?
- Does every top risk have a named owner?
- Is the capability registered and its CAAT record open?
- Could someone new pick this up without phoning anyone?

If you can, congratulations: you have done more meaningful security work than many programmes manage before go-live. Next, we plan.
