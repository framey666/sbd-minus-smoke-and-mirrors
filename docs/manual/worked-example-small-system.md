> **Unofficial. Not MOD or NCSC endorsed.** All examples are notional. Any resemblance to a real programme would be deeply alarming.

# Worked example 3: a small system, all seven steps

> **Notional example.** The regiment, the goat, the gateway, the streaming service, the satellite provider, every risk and every score on this page are invented. No real regiment, mascot or supplier sits behind any of it. The control mechanics are real; the brass band is optional.

Most of this book follows a trebuchet, because big programmes show every moving part. The trouble is that big programmes also teach small teams the wrong lesson. Somebody with a single gateway, a two-person team and a Thursday afternoon reads about the trebuchet's forty-row control set, and concludes either that they need forty rows too, or that Secure by Design isn't for the likes of them.

Neither is true. This page walks one small system through all seven steps, start to finish, so you can see what proportionate looks like when it's written down. The goat has appeared in a box at the end of most chapters. This is the whole story in one place.

The short version: the complete security pack for this system is about six pages, took roughly three working days spread over two months, and holds up to a sensible reviewer. Proportionate means smaller. It doesn't mean absent.

## The system, in one paragraph

The regiment's mascot is a goat called Mabel, who holds the rank of lance corporal and has firm views on music. She will tolerate brass band and nothing else. The regiment wants music piped to her paddock. The paddock has no network cable, and the regiment's internet connection blocks streaming services, quite rightly, so the plan is a small gateway: a standard catalogue mini-PC in the paddock hut, a commercial satellite terminal on the hut roof, a subscription to a commercial streaming service, and an outdoor speaker. The goat major picks the playlist on a small touchscreen in the hut. The regiment's IT support team look after the box. The SRO is the regimental second-in-command, who was not consulted about this and will be signing things anyway. The DTSL looks after eleven small systems across the brigade and has given the goat half a day a month.

Read that paragraph again and you'll spot the only security problem worth having. The hut already has a network socket, because the quartermaster's stores system uses it. The installer's first plan was to plug the gateway into that socket so IT support could manage it. That would put a box with its own private internet connection, via satellite, directly on the regimental network. A side door round the regiment's front door, installed to play brass band music to a goat.

Everything below follows from spotting that early.

## Step 1: Context

**What you produce:** a context statement of six lines, a boundary diagram, a risk appetite, and a CAAT registration. Time: one afternoon.

| Context statement | |
|---|---|
| Purpose | Stream brass band music to the regimental mascot's paddock, daily, 0700 to 1900 |
| Boundary | Gateway (mini-PC, regimental standard build), satellite terminal, speaker, touchscreen |
| Data | Playlists, one streaming service account, device logs. No personal data beyond the account login |
| People | Goat major (playlist), IT support (admin), the goat (listener, no account) |
| Suppliers | Streaming service and satellite provider (commodity, standard terms); hardware from the normal IT catalogue |
| Interdependencies | Regimental network for management only. Must not create any other route into it |

```mermaid
flowchart LR
    subgraph OUT[Outside: commodity providers]
        STR[Streaming<br/>service]
        SAT[Satellite<br/>provider]
    end
    subgraph HUT[Paddock hut: the boundary]
        TERM[Satellite<br/>terminal]
        GW[Gateway<br/>mini-PC]
        TS[Touchscreen]
        SPK[Speaker]
    end
    NET[(Regimental<br/>network)]
    STR --> SAT
    SAT -- "music" --> TERM
    TERM --> GW
    TS --> GW
    GW --> SPK
    NET -. "management only:<br/>the one risk worth having" .-> GW
```

Four boxes inside the line, and one dotted line that matters more than the rest put together. If you only draw one diagram for a small system, draw this one: what's inside, what's outside, and every connection that crosses the line. [Chapter 1](01-context.md#what-a-boundary-looks-like) shows how to draw it, arrow by arrow.

**Risk appetite.** "The goat must not be exposed to anything other than brass band music. The gateway must not create any new way into the regimental network." The first sentence is a joke. The second is the actual appetite, and it's the most useful sentence on this page, because it turns a vague worry into a testable requirement.

**Categorisation.** Confidentiality low (it's a playlist), integrity low (worst case: the wrong music), availability low (worst case: silence, and a goat with a grievance). The gateway itself is low impact on every axis. What it's *connected to* is not. Hold that thought.

**DPIA screening.** One account login, owned by the regiment. No personal data processed. Screening recorded as "no DPIA needed", with the date and the reason. That's two lines, and it answers the question before anyone asks it.

**CAAT.** Registered, like every capability, however small. The foundation questions took forty minutes, most of them answered "not applicable, because" with the reason.

## Step 2: Plan

**What you produce:** a Security Management Plan of half a page. Time: an hour.

| SMP item | Answer |
|---|---|
| Who looks after security | IT support (day to day), DTSL (advice, half a day a month), SRO (risk decisions) |
| Risk method | The regiment's standard five-point scales, same as its other small systems. No new method |
| Testing | A vulnerability scan before go-live and every quarter after; one reachability test before go-live and after any network change |
| Reviews | Quarterly, as one agenda item at the regiment's small systems review |
| The one date that matters | Satellite service certificate renewal, every twelve months. Owner: IT support team lead, by name. Reminder set for 30 days before |
| Budget | Subscription, satellite service and replacement hardware in year 5, all in the regimental IT line |

That's a complete plan. It says who, how, when and with what money, and it names the single thing most likely to cause an outage. It doesn't have an introduction, a document history table running to two pages, or a section headed "Scope of this document".

Note what it borrowed. The risk method, the review meeting and the scanning tool already existed for the regiment's other small systems. A small system's plan should mostly be pointers to things that are already there.

## Step 3: Risk management

**What you produce:** a threat assessment of three lines, and a risk register with four risks. Time: half a day, including the argument.

**Who might bother.** Nobody is targeting the goat. The realistic threats are untargeted: automated scanning and commodity malware arriving over the satellite link, the streaming service having a bad day, and the drummers. The drummers are covered below.

**The register.**

| | R1 | R2 | R3 | R4 |
|---|---|---|---|---|
| Statement | Because the gateway has its own internet connection and would sit on the regimental network, an attacker who reached it over the satellite link could use it as a way into the network, leading to compromise of systems far more important than the music | Because the satellite service certificate expires every twelve months, a missed renewal would cut the link, leading to no music until it's sorted | Because the music comes from a commercial service MOD has no say over, a compromise or change at the provider could push unwanted content or code to the gateway, leading to the wrong music or a misbehaving gateway | Because the gateway runs software that will have vulnerabilities, an unpatched one could be exploited over the satellite link, leading to the gateway being taken over |
| Owner | SRO, shared with the regimental network's owner | IT support team lead | SRO | IT support team lead |
| Inherent | Likelihood 3, impact 4 | Likelihood 4, impact 2 | Likelihood 2, impact 2 | Likelihood 3, impact 2 |
| Treatment | Treat: own segment, no route from the gateway into the network | Treat: named owner, dated reminder | Tolerate: contained by R1's segment | Treat: standard build patching |
| Residual | Likelihood 1, impact 4: within appetite once tested | Likelihood 2, impact 2 | Likelihood 2, impact 2 | Likelihood 1, impact 2 |

Notice the shape. Three of the four risks are minor, and their treatment is either cheap or nothing. One risk is above appetite, and it isn't about music at all. It's about the network the gateway touches. Its impact is 4 because of what's on the other side of that dotted line, not because of anything the gateway holds.

R1 also lands on someone else's system, so the regimental network's owner was told, in writing, and the risk sits on their register too, pointing back here. That's evidence test T3.08 in Appendix A, and it's the one small teams most often miss, because the risk feels like "theirs" rather than "ours". It's both.

**What didn't make the register.** The drummers would very much like to swap Mabel's playlist for something with a beat. The touchscreen is in a hut with a padlock, and the worst outcome is a confused goat. Impact 1, no harm to anyone, recorded as "considered and not a risk" in one line so nobody has to reconsider it next quarter. Likewise "hostile state targets the goat": considered, laughed at, written down anyway. A register is better for showing what you thought about and rejected, as long as the rejection has a reason.

## Step 4: Define security controls

**What you produce:** a control set of three rows, plus a line saying what's inherited. Time: two hours.

| Control | Treats | CSF 2.0 | Owner | Evidence | Target |
|---|---|---|---|---|---|
| C1. The gateway sits in its own network segment. The only permitted flow is management traffic *from* the regiment's management server *to* the gateway. Nothing from the gateway can start a connection into the regimental network | R1 (and contains R3, R4) | PR.IR-01 | Regimental network team | Firewall rule export; reachability test record | 3 |
| C2. The gateway runs the regimental standard build and receives its patches on the standard schedule | R4 | PR.PS-02 | IT support (inherited from the standard build) | Standard build compliance report, filtered to this device | 2 |
| C3. The satellite service certificate is renewed before expiry by a named owner, with a reminder 30 days before | R2 | ID.AM-08 | IT support team lead | Renewal record; calendar entry | 1 |

**Inherited from the regimental network and standard build:** admin identity and authentication, endpoint protection, logging of admin access, incident response, and physical security of the hut (a padlock and a goat). These are scored on the regiment's evidence, checked once to confirm the gateway is actually covered, not copied into a separate pile of paperwork.

**Controls we considered and left out**, because no risk needs them:

| Not added | Why not |
|---|---|
| Encrypting the music at rest | It's brass band music, and it's already on the internet |
| Data loss prevention | There's no data to lose |
| Detection rules for the paddock in the security monitoring service | Nothing on the gateway would tell an analyst anything they need. The network side of C1 is already monitored as part of the regimental network |
| Multi-factor authentication for the goat | The goat has no account. The goat major has a PIN on the touchscreen, which is proportionate to the threat of drummers |
| A separate backup and recovery design | Recovery is "rebuild from the standard build and re-enter the streaming login": half a day, written in one line in the SMP |

That second table is worth as much as the first. Every control left out, with a reason, is a conversation you won't have to have again at the next review. And it's the book's rule in action: no risk or requirement, no control.

The target column comes from the [Chapter 8](08-measuring-it.md) table. C2 and C3 treat impact-2 risks, so 2 and 1 are plenty. C1 is the interesting one. It treats an impact-4 risk, so it gets a target of 3, even on a goat's music player. A small system can still have one control that's guarding something big. Hold that one to the standard of what it protects, and let the rest be small.

## Step 5: Supply chain

**What you produce:** a supplier list of three lines, and a note of what you can't control. Time: an hour, plus waiting for an email from the commercial team.

| Supplier | What they provide | How critical | What MOD can ask of them |
|---|---|---|---|
| Streaming service | The music | Low: worst case is the wrong music, or none | Nothing. Standard consumer terms, take them or leave them |
| Satellite provider | The link | Low: worst case is silence | Nothing beyond the published terms |
| IT catalogue vendor | The mini-PC | Low | The normal catalogue arrangements. The device is rebuilt with the standard build on arrival, so the vendor's software never runs |

This is the normal position for commodity services, and it's honest to say so. You can't flow down requirements to a streaming service. You can't send it a questionnaire. What you can do is the move from Chapter 3: **when you can't control the supplier, contain the connection.** C1 means that whatever the streaming service or the satellite provider get up to, the worst outcome stays inside the paddock hut.

Two loose ends, both closed in writing. The commercial team confirmed which buying route the subscription went through and whether any contract-level cyber risk assessment applied to it. Don't guess at that one; ask the people whose job it is. And exit is simple: cancel the subscription, and the providers hold nothing of MOD's beyond the account details.

## Step 6: Assure, verify, test

**What you produce:** two test records and an SRO acceptance. One page between them. Time: half a day.

The test plan came straight from the register. R1 is the only risk above appetite, and C1 is the control that answers it, so the one test that really matters is whether C1 works.

| Test | What was done | Result | Treats |
|---|---|---|---|
| T1. Vulnerability scan | Scanned from the regimental scanner, over the management flow, before go-live | One medium finding: the streaming app's built-in web server was listening on the segment, for a "cast to speaker" feature nobody needed. Feature switched off, rescanned clean | R4 |
| T2. Reachability | From the gateway, tried to reach every regimental network range and the management server. Then checked the firewall: exactly one rule, management inbound | Nothing reachable. One rule, as designed | R1 |

T2 is the whole case. It turns C1 from a sentence in a document into a fact somebody watched happen, and it's a test that would fail loudly if anyone ever "temporarily" plugged the gateway into the stores socket. T1's finding went where every finding should go: mapped to a risk (R4), fixed, retested, recorded. Small, but closed.

**No CHECK ITHC.** A full health check by a CHECK provider would cost more than the whole system and couldn't tell the SRO anything T2 didn't. The DTSL wrote one paragraph saying so, which the SRO agreed to. A reviewer will accept "we didn't, and here's why" far more readily than silence.

**SRO acceptance.** One paragraph, signed and dated: "I accept the residual risks R1 to R4 as described. R1 is within appetite on the evidence of test T2. R3 is tolerated. The gateway may go live." The second-in-command read it in four minutes and asked whether the goat had been consulted. She had not.

## Step 7: Through-life

**What you produce:** almost nothing new, which is the point. Time: ten minutes a quarter, plus an hour a year.

The routine is three things, all in the SMP already: a vulnerability scan every quarter, the certificate renewal every year with a named owner, and a change check whenever the streaming service changes its terms or the network team changes the segment. The quarterly review is one agenda item at the regiment's small systems meeting: anything changed, any scan findings, is the certificate date still right, does R1's evidence still hold.

Here is what actually happened over two years. None of it was dramatic.

| When | What happened | What it touched | What was done |
|---|---|---|---|
| Quarter 2 | The streaming service added a "listen with friends" feature needing new outbound connections | R3 | Change check: outbound via satellite only, segment unchanged. No change to risk. Two lines in the record |
| Quarter 3 | Network team re-addressed the regiment's network | C1, R1 | Event trigger: T2 rerun the same week. Still nothing reachable. C1's second dated test, which takes it to level 3 |
| Quarter 4 | Certificate renewed, 26 days before expiry | R2 | Renewal record filed. C3 meets its target |
| Year 2 | The second-in-command posted out | All | New SRO briefed in twenty minutes from the one-page register, and re-signed the acceptance. A risk acceptance belongs to a person, so a new person re-signs it |
| Year 2 | Mabel retired to a farm. Her successor, Lance Corporal Mabel II, inherited the gateway and the playlist | Access | The goat major role also changed hands. Touchscreen PIN changed the same day. Which is more than can be said for many human leavers |

Look at quarter 3. That's the review that earned its keep. Nothing in the calendar said "retest C1 now"; the network change did. An event trigger caught it, and the same test that proved C1 at go-live proved it again. That's also how C1 reached its target of 3: two review cycles, two dated records, no extra paperwork.

**CAAT at the end of year 2.**

| Control | Target | Score | Why |
|---|---|---|---|
| C1 Segment | 3 | 3 | Two dated reachability tests, one triggered by a real change |
| C2 Patching | 2 | 2 | Inherited. The standard build report covers the gateway, checked at each quarterly review |
| C3 Certificate | 1 | 2 | Renewed on time with a record. Above target, and nobody tried to push it further |

The scoring took twenty minutes. Nobody tried to get the brass band to a 3.

## The whole pack

Here is everything the gateway has, start to finish. If a board asks for a Security Management Plan, a risk register, a threat assessment, a BC/DR plan and a CAAT record, these are them. Some are a line long, and a line is enough.

| Artefact | Size | Built in |
|---|---|---|
| Context statement and boundary diagram | Half a page | Step 1 |
| Risk appetite and categorisation | Four lines | Step 1 |
| DPIA screening | Two lines | Step 1 |
| Security Management Plan, including BC/DR and the renewal date | Half a page | Step 2 |
| Threat assessment | Three lines | Step 3 |
| Risk register, including "considered and not a risk" | One page | Step 3 |
| Control set, inherited list and "left out" list | One page | Step 4 |
| Supplier list and exit note | Half a page | Step 5 |
| Test records and SRO acceptance | One page | Step 6 |
| Quarterly review notes | A few lines each | Step 7 |
| CAAT record | Three controls, all evidenced | Steps 1, 6, 7 |

About six pages, three working days, two years of service, and every page means something. Compare that with the alternative, which is a sixty-row template copied from a large programme and filled in with "N/A" fifty-seven times.

## The trap

Small systems fail in one of two directions.

**"It's only music."** The system is so obviously trivial that nobody does steps 1 to 3, and nobody draws the boundary. So nobody notices that the installer plugged a box with its own satellite link into the stores socket. The gateway's own risk was always trivial. The risk it *created* was not. You only find that by drawing the diagram.

**The big template.** Somebody hands the team the trebuchet's templates. They spend three weeks writing a security architecture for a speaker, and by the end nobody can see the one risk that matters under the forty that don't. Paperwork in bulk doesn't make a small system safer. It hides the dotted line.

The fix for both is the same: do every step, and let each step be as small as the system allows. If a step is genuinely one line, write the line.

## For suppliers

If you deliver small systems to MOD, this is the pack to aim for. Lead with the boundary diagram and the risk appetite, because a reviewer who can see the boundary in ten seconds will read the rest kindly. Point at inherited controls rather than restating them. And when you can't control a sub-supplier, say so plainly and show the containment. "We can't flow requirements down to a commodity streaming service, so it sits in its own segment, tested on this date" is a much stronger answer than a questionnaire nobody at the streaming service will ever fill in.

## Good enough check

- A stranger can draw the boundary from the context statement: yes, four boxes and one dotted line.
- Every risk has a decision and an owner, including the tolerated ones: yes, R1 to R4.
- Every control traces to a risk, and every risk without a control says why: yes.
- The risk that lands on another system is on that system's register too: yes, R1.
- The one control that matters has a test that would fail if it broke: yes, T2.
- Inherited controls are named and checked for coverage, not copied: yes.
- Reviews are triggered by events as well as the calendar: yes, quarter 3.
- Targets come from risk, and one small system can still have one high target: yes, C1.

If your small system can tick those eight, it has done Secure by Design properly. If it can tick them in six pages, even better.
