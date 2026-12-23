> **Unofficial. Not MOD or NCSC endorsed.** All examples are notional. Any resemblance to a real programme would be deeply alarming.

# Worked example 4: closing the loop after the ITHC

> **Notional example.** SPANNER, Sprocket & Daughters Ltd, the testers, the findings, the scores and every decision below are invented. The technique IDs and names come from the public MITRE ATT&CK knowledge base; no exploit detail is given or needed.

Here's how it usually goes. The ITHC report arrives as a PDF. Someone copies the findings into a spreadsheet called "Remediation plan v3 FINAL", sorts it by severity, and colours the criticals red. The criticals and highs get fixed and retested. The mediums get "accepted". Six months later the spreadsheet has 40 rows, nobody knows which risk any of them belongs to, and the CAAT scores haven't moved since before the test. The test happened. Nothing learned from it reached anything that matters.

Nobody designs it that way. The report arrives in one format, the register lives in another, and a spreadsheet is the quickest bridge between them. The trouble is that the bridge becomes the destination.

This page shows the other way, on SPANNER. [Worked example 1](worked-example-threat-model.md) built the threat model and the three test routes. [Worked example 2](worked-example-lenses.md) scored the controls and recorded the SRO's four decisions before go-live. This page picks up when the testers have gone home, and ends with SPANNER going into service. [Worked example 6](worked-example-first-review.md), its first quarterly review, carries on from there.

```mermaid
flowchart LR
    TM[Threat model<br/>and ITHC scope] --> RPT[ITHC report<br/>9 findings]
    RPT --> TRI{{Triage into<br/>the register}}
    TRI --> RT{{Retest<br/>from risk}}
    RT --> CS[Scores, evidence,<br/>lens rerun]
    CS --> SRO([SRO: go live?])
    SRO --> Q1([Step 7])
    TRI -.-> OUT[Other owners,<br/>assessors]
```

## Part 1: what came back

The ITHC provider (a CHECK company, booked at step 2, which is the only reason there was a slot) had four days. They got worked example 1's three routes as objectives, plus a vulnerability and configuration assessment of the SPANNER boundary. Two things in the rules of engagement are worth copying:

- **Route A started from an assumed breach.** Nobody phished real Sprocket staff. Sprocket created a support account for the testers, and the question was what that account could do next. That's cheaper, kinder, and tests the part that matters.
- **Passes were reported too.** The testers were asked to say which objectives they *couldn't* reach, and how hard they tried. A pass is evidence. A report that only lists failures throws half of it away.

Here's the report, boiled down. Finding IDs are prefixed IT, so they don't get muddled with worked example 1's flows (F1 to F8).

| Finding | Route | What the testers found | Tester's severity | ATT&CK |
|---|---|---|---|---|
| IT-01 | C | With the tablet offline, the same engineer could countersign their own safety-critical job, because the offline check compared names, not two separate sign-ins | Medium | None: insider process route |
| IT-02 | C | Two forced sync conflicts were both queued for review, not silently resolved | Pass | None |
| IT-03 | C | Nothing could be read from a locked tablet "lost" in a vehicle park | Pass | None |
| IT-04 | A | A shared break-glass admin account in Sprocket's tenancy signed in with a password alone | High | T1078.004 Valid Accounts: Cloud Accounts |
| IT-05 | A | From the support account, the testers reached a standing admin account, added an access key, and nobody at MOD noticed during the four days | High | T1078.004 Valid Accounts: Cloud Accounts; T1098.001 Account Manipulation: Additional Cloud Credentials |
| IT-06 | A | With admin rights, the testers couldn't delete or change the backups | Pass | T1490 Inhibit System Recovery (attempted) |
| IT-07 | B | The site-to-site VPN to Doris was still up, and the connector could reach services on Doris beyond the named calls | Medium | T1021 Remote Services; T1046 Network Service Discovery |
| IT-08 | Scan | An unsupported component on the Doris host, with a published exploit | Critical | T1210 Exploitation of Remote Services |
| IT-09 | Scan | Older TLS settings allowed on the planners' web front end, inside the MOD network | Medium | None |

Look at the severity column and then look at the routes. The two findings that matter most to SPANNER, IT-01 and IT-07, are both rated Medium. The Critical, IT-08, isn't even on SPANNER. That's not the testers being wrong. Severity scores rate how bad a weakness is on the component in general. Only you know what the component is *for*. Chapter 6 said it: severity is an input, not the answer.

## Part 2: triage against the register, not into a spreadsheet

Every finding gets two questions. Which risk does it touch? And what kind of finding is it? There are only six kinds, and each one has a different home.

```mermaid
flowchart TB
    F[Finding] --> Q1{Touches a risk<br/>on our register?}
    Q1 -- yes --> Q2{What does it show?}
    Q2 --> K1[Control doesn't<br/>work as stated:<br/>score drops]
    Q2 --> K2[Decision not<br/>carried out:<br/>residual returns]
    Q2 --> K3[Known gap<br/>confirmed: evidence<br/>for the acceptance]
    Q2 --> K4[Control held:<br/>evidence, score<br/>may rise]
    Q1 -- no --> Q3{Someone else's<br/>system?}
    Q3 -- yes --> K5[Tell its owner;<br/>record the dependency]
    Q3 -- no --> K6[Hygiene: routine fix.<br/>Check the threat<br/>model missed nothing]
```

The DTSL and Sprocket's lead engineer did the triage in a morning, with the report on one screen and the register on the other.

| Finding | Risk | Kind | Control | What it changes |
|---|---|---|---|---|
| IT-01 | R1 | Control doesn't work | C02 | C02 had just been built for go-live. It can't score 2 until it works across the whole boundary, offline included |
| IT-02 | R1 | Control held | C04 | Test record for C04: 1 to 2 |
| IT-03 | R6 | Control held | C23, C24 | More evidence; no score change |
| IT-04 | R2 | Control doesn't work | C07 | One account outside phishing-resistant MFA means C07 isn't in place across the boundary: 2 to 1 until fixed |
| IT-05 | R2 | Known gap, confirmed | C08, C10 | Nothing new, and nothing to fix today: the SRO accepted both gaps for three months. But the acceptance is now evidenced, not theoretical |
| IT-06 | R2 | Control held | C09 | Second test record for C09, from an attacker's angle |
| IT-07 | R3 | Decision not carried out | C14, and the SRO's decision | The SRO decided "no live connection to Doris" and that wasn't true. R3's residual goes back to where it was before the decision |
| IT-08 | None | Someone else's | - | Doris belongs to the stores inventory capability. Tell its owner. For SPANNER, it's a reason R3's likelihood rises if the live link ever returns early |
| IT-09 | None | Hygiene | - | Fix under routine vulnerability management. Flow F3 was deliberately left out of the threat model; the reason (MOD network only, cleared users) still holds |

Two of these deserve a closer look.

**IT-07 is the one people miss.** It isn't a broken control in the usual sense. The SRO had dealt with R3 by removing the route: a nightly export instead of a live connection. That decision only works if someone actually unplugs the cable. Nobody did, because the VPN was "left up for testing" and then forgotten. A finding that shows a *decision* wasn't carried out is worse than a broken control, because the SRO thinks the risk is gone. The register has to say plainly that it wasn't.

**IT-09 traced to nothing.** That's the moment to check the threat model, not to shrug. A finding with no risk means either the threat model has a gap, or the finding doesn't matter much. Here the threat model had already looked at F3 and written down why it wasn't taken further. The reason still held, so IT-09 is housekeeping. If the reason hadn't held, IT-09 would have become a new risk, in Chapter 3's format, with an owner.

## Part 3: the register is the remediation plan

Here's what changed in the register. Only three risks moved, and each change says why. Likelihood and impact are on the Chapter 3 five-point scales.

| Risk | Residual before the ITHC | What the findings showed | Decision | Residual at go-live |
|---|---|---|---|---|
| R1 | Likelihood 3, impact 5: outside appetite. Go-live condition: C02 and C04 in and tested | C04 works (IT-02). C02 can be bypassed offline (IT-01) | **Contain now, fix properly next release.** Countersign for safety-critical tasks needs a live connection until the offline check is fixed. Engineers with no signal use the paper countersign card, which they already carry. Tester retest of the real fix in Q1 | Likelihood 2, impact 5: inside appetite with the containment in place, and C05's weekly paper sample still running |
| R2 | Likelihood 3, impact 4: outside appetite, accepted for three months with a date | Break-glass account outside MFA (IT-04). Standing admin and no MOD visibility, confirmed (IT-05). Backups held (IT-06) | **Fix IT-04 before go-live.** Hardware key on the break-glass account, stored in Sprocket's safe with a two-person log. Acceptance of C08 and C10 stands, date not extended | Likelihood 3, impact 4: still outside appetite, still accepted, now with evidence of exactly what the gap allows |
| R3 | Likelihood 1, impact 5: route removed by the nightly-export decision | The route wasn't removed (IT-07) | **Remove it, today.** Tunnel torn down while the testers were still on site; they confirmed it the same afternoon | Likelihood 1, impact 5, now true. Doris's own weakness (IT-08) noted as a condition on the live link coming back |

Each finding ID goes into the evidence column of the control it touched. Each retest record goes there too, with a date. So the trace runs both ways: from the report to the register, and from any score back to the test that set it. There's no other list. The register says what's broken, who owns it, what was decided and by when. That's all a remediation plan ever was.

What happened to the six findings that weren't in the table above? The passes became evidence. IT-08 went to Doris's owner, with SPANNER's interest in it written down. IT-09 went into Sprocket's routine patching queue, with a date. And all nine went to the Cyber Security Assessors as routine (ISN 2023/09 para 42), because another programme with a Doris of its own might like to know.

## Part 4: deciding what to retest, from risk

The project had funded two tester days for retesting, and not a minute more. This is normal. The usual way to spend them is by severity: retest the criticals and highs, and do the rest internally or not at all.

Try that on SPANNER:

| Spend by severity | What happens |
|---|---|
| IT-08 (Critical) | Not SPANNER's to fix. Doris can't be patched this year anyway. Tester time wasted |
| IT-04 (High) | Fixed and worth checking. Fair enough |
| IT-05 (High) | Nothing to retest: the fix is months away, by design |
| IT-01 and IT-07 (Medium) | Not retested by the testers. These are the two that touch impact 5 risks, one of them on the highest-target risk on the register |

So the DTSL set the retest rules from the register instead, and wrote them into the SMP so the next test doesn't have to argue about it:

| If the finding touches | Retest by | When | SPANNER |
|---|---|---|---|
| A risk with a target of 4, or an SRO decision | The testers | Before go-live. Ask while they're still on site: a same-day check often costs nothing | IT-07 |
| A risk with impact 5 | The testers | Funded, once the real fix lands. Internal evidence for any containment meanwhile | IT-01 |
| A risk with impact 4 | Internal, with strong evidence. Added to the next ITHC's scope | Before go-live if it's a quick fix | IT-04 |
| A gap already accepted with a date | Nobody, yet | When the fix lands, as a condition of the acceptance | IT-05 |
| Impact 3 or less, or no risk | Internal: rescan or configuration check | Routine patching cycle | IT-09 |
| Someone else's system | Its owner decides | - | IT-08 |

The two tester days, spent from risk:

| Retest | Tester time | Status at go-live |
|---|---|---|
| IT-07, tunnel gone and connector limited to the nightly export | An hour, on site, during the test week | Passed |
| IT-01, offline countersign fixed properly | One day, in the first quarter, after the next release | Booked |
| C08 and C10, once standing accounts are removed and the log feed is live | Half a day, held back | Reserved, as a condition of R2's acceptance |
| Contingency | Half a day | Unspent |

Internal retesting was fine for the rest, as long as the evidence was real (Chapter 6, step 5). For IT-04, that meant Sprocket's configuration export showing the hardware key on the break-glass account, plus Sprocket's engineer re-running the testers' own test case with the DTSL watching on a screen share. Ten minutes, recorded, attached to C07. For IT-01's containment, the DTSL ran the testers' scenario on a test tablet with the network off and got a refusal, with a screenshot and a log line. "Fixed, per engineer" appeared nowhere.

Budget-limited retesting isn't the problem. Spending the limited budget on the wrong findings is.

## Part 5: the scores, and what the SRO saw

Four controls got new evidence from the test, and three of them moved. Every move has a finding behind it:

| Control | Before the ITHC | During | At go-live | Why |
|---|---|---|---|---|
| C02 Second-person countersign | 1 | 1 | 2 | Built, bypass found (IT-01), contained and re-tested internally. Scored on what's in place: countersign that works everywhere it's allowed |
| C04 Sync conflicts queued | 1 | 2 | 2 | Built and tested (IT-02) |
| C07 Phishing-resistant MFA for supplier admins | 2 | 1 | 2 | One account outside it (IT-04), fixed and re-tested internally |
| C09 Immutable backups | 2 | 2 | 2 | Second test record (IT-06). Still 2: level 3 needs two review cycles in service |

Note C07's dip. For three days, the weakest-link rule (Chapter 8, rule 3) would have shown PR.AA-03 at 1. An average would have hidden it among the other controls behind that outcome. That's the point of the rule: one admin account outside MFA is the account an attacker uses.

Then the DTSL reran the lens on the updated control list. Same command as worked example 2, new file name:

```
python lens/lens_capability.py spanner-golive L2
```

<!-- begin: sro -->
| Risk | Priority | Short now: fix before service (score / due) | On track: climb in service | At target |
|---|---|---|---|---|
| R1 False maintenance sign-off returns unsafe equipment to use | High | C05 Sign-off checks reviewed by supervisors (0 / 2) | C01, C02, C03, C04 | - |
| R2 Supplier admin phished; records and backups encrypted | High | C08 Just-in-time admin access approved by MOD (1 / 2); C10 MOD visibility of supplier admin activity (0 / 2) | C06, C07, C09 | - |
| R3 Connector used as a bridge into Doris and the MOD network | High | C11 Brokered interface allowing only named calls to Doris (1 / 2); C12 Least-privilege service account on Doris (1 / 2); C15 Connector activity monitored (1 / 2) | C13, C14 | - |
| R4 Fleet availability picture mapped by a hostile state | Medium | C16 SRO and data owner decide how the aggregate is handled (1 / 2); C19 Bulk-read alerts (0 / 2) | - | C17, C18 |
| R5 Malicious code shipped through the supplier's build pipeline | Medium | None | C20, C21, C22 | - |
| R6 Stolen tablet's offline cache read | Low | None | - | C23, C24 |
<!-- end: sro -->

Compare it with [worked example 2's SRO view](worked-example-lenses.md#the-sro-view-what-youre-accepting). R1's "short now" list went from three controls to one, and that one (C05) is covered by the SRO's paper-sample acceptance. Everything still short on R2 and R3 is short on purpose, under a dated decision. In the CAAT view, PR.DS-01 moved from short to on track, because C04, its weakest control, is now at 2. PR.AA-05 is still short, but its weakest link is now C08, which is accepted, rather than C02, which wasn't. Same score, very different story, which is why the CAAT view names the weakest control and not just the number.

The SRO got one page. For each top risk: is it covered, can we prove it, is what's left acceptable?

| Risk | Covered? | Proven? | Acceptable? |
|---|---|---|---|
| R1 | Yes, with the offline countersign contained until the next release | Yes: IT-02 pass, IT-01 containment tested internally, tester retest booked | Yes, inside appetite with the containment and the paper sample |
| R2 | Partly. C08 and C10 are the gaps already accepted | Yes, uncomfortably: IT-05 shows exactly what the gap allows | Outside appetite, accepted until the date already set. Not extended |
| R3 | Yes, by not having the route at all | Yes: IT-07 retest on site | Yes, while the nightly export stands |

The SRO's decision: go live. No new acceptances. One note in the decision record, in the SRO's own words: "The R2 acceptance date is firm. The test shows the gap is real." That sentence is why [the first quarterly review](worked-example-first-review.md) refused to accept R2 again and funded the fix.

## What went into step 7

| To | What |
|---|---|
| Q1 change pack | IT-01's tester retest, due after the next release. The R2 and C05 acceptances, expiring this quarter. The nightly-export decision, due for review |
| Next ITHC scope | IT-04 (internally retested, worth a second look). Route A again once C08 and C10 land. Route B in full once the live link to Doris is proposed |
| Doris's owner | IT-08, and a note that SPANNER's live link depends on it |
| Cyber Security Assessors | All nine findings, with their triage |
| Sprocket's patching queue | IT-09, with a date |
| The support team | The open fixes and acceptances, each with an owner, in [the handover record](07-through-life.md#what-the-record-looks-like) |

## Good enough check

Against [Chapter 6's table](06-assure-verify-test.md#good-enough-looks-like):

- Every finding is linked to a risk, or has a written reason why not: yes, nine of nine, including the two with no SPANNER risk.
- Every finding has a decision, an owner and a date, in the register: yes.
- Retests chosen from the risk each finding touches, not from the tester's severity: yes, and the tester days went to the two Mediums that mattered.
- Internal retests have evidence a stranger could check: yes, a configuration export, a witnessed re-run and a refused test case.
- Scores moved only where a finding moved them, and the lens was rerun: yes, three controls.
- The SRO got decisions to make, in their own terms: yes, one page.
- There's no separate remediation spreadsheet: correct. There's nowhere for one to go.

It took about two days of the DTSL's time across the fortnight after the report, most of it waiting for Sprocket's release. The triage itself was a morning. The spreadsheet version would have been quicker to start and would never have finished.

## Get the files

The go-live control list: [spanner-golive-controls.csv](../files/examples/spanner-golive-controls.csv), with the finding IDs in its evidence column. The risks are unchanged from worked example 2: no finding revealed a new route, which is itself a small check on the threat model. They're copied as [spanner-golive-risks.csv](../files/examples/spanner-golive-risks.csv) so the lens can find them.

The lens's output: [spanner-golive-sro-view.csv](../files/lens-output/spanner-golive-sro-view.csv) and [spanner-golive-caat-view.csv](../files/lens-output/spanner-golive-caat-view.csv).

The SRO table above is rebuilt by `python lens/build_all.py`, like worked example 2's. The words around it aren't.
