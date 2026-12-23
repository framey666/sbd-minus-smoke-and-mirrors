> **Unofficial. Not MOD or NCSC endorsed.** All examples are notional. Any resemblance to a real programme would be deeply alarming.

# Worked example 6: SPANNER's first quarterly review

> **Notional example.** SPANNER, Sprocket & Daughters, Doris and everything that happened to them are fictional. The system, its risks R1 to R6 and controls C01 to C24 come from [worked example 1](worked-example-threat-model.md) and [worked example 2](worked-example-lenses.md); the go-live ITHC and its findings are in [worked example 4](worked-example-remediation.md).

This one is short, because a good review is. SPANNER went into service at the end of [worked example 4](worked-example-remediation.md). Three months later, the in-service DTSL runs the first quarterly review, using the [review kit](appendix-f-review-kit.md) in Appendix F.

## The change pack

At entry to service, SPANNER's SRO made four decisions, [recorded in worked example 2](worked-example-lenses.md#the-sro-view-what-youre-accepting). Three of them came due at the first quarterly review, which is exactly why they were dated. Here's the pack:

| Input | What was in it | Risk touched |
|---|---|---|
| Threats | An advisory on criminal groups phishing IT suppliers' admins with repeated push prompts | R2 |
| Changes | Sprocket brought in a subcontractor for out-of-hours tablet support, closing the gap in [the handover record](07-through-life.md#what-the-record-looks-like) | R2, R5 |
| Findings | Nothing new from scans. The ITHC's Route C retest passed | R1 |
| Incidents | Two sync conflicts in the quarter. Both were queued for review, not silently resolved | R1 |
| Stale evidence | C23 (tablet encryption, inherited from MOD tablet management) scored 3 on a compliance report now five months old | R6 |
| Risks on the move | C05's paper-sample acceptance ends this quarter. C08 and C10's three-month acceptance ends this quarter. The R3 nightly-export decision was due for review | R1, R2, R3 |

## What the meeting found

It took 28 minutes.

- **R1 got better.** The two queued sync conflicts are the first cycle of real-world records for C04, and the retest is evidence for C02. The in-app supervisor review (C05) shipped in month two, so the paper sample was stopped. C05 moved from 0 to 2. One more clean cycle and C04 can go to 3.
- **R6 dropped a level on paper.** C23's evidence was older than one cycle, so under rule 2 of [the rubric](08-measuring-it.md#four-rules-that-stop-the-drift) it fell from 3 to 2. The fix was one email to the tablet management service for its current report, which arrived the next day. Rule 4 (inherited controls carry their source's evidence) did the rest. No real risk change, but this is how stale evidence quietly piles up if nobody's counting.
- **R2 got worse.** The advisory raised the likelihood of the very attack R2 describes. C07 (phishing-resistant MFA) holds against push-prompt phishing, but the subcontractor's new admins had been set up with ordinary push prompts, so C07 dropped from 2 to 1 for part of the boundary. Standing admin accounts still existed (C08 at 1) and MOD still couldn't see admin activity (C10 at 0). The acceptance was about to expire. Residual risk: outside appetite. Escalated.
- **R3 held.** The brokered interface (C11) was built and tested, now at 2. The least-privilege account (C12) wasn't finished. The review recommended keeping the nightly export for another quarter.
- **The subcontractor** was checked as a change. New people with access to tablets, so it went back through step 2 at light weight: supplier assurance (C22) extended to cover them, and their admins added to the scope of C08.

## What the SRO decided

The SRO's page had two lines on it.

| Risk | Decision | Condition | Owner, date |
|---|---|---|---|
| R2 | Not accepted again. Fund the fix | Subcontractor admins moved to phishing-resistant MFA now; standing admin accounts removed within four weeks, paid for from the in-service budget; log feed (C10) in the next contract change, with a date | Commercial lead and DTSL, four weeks for C08, next contract change for C10 |
| R3 | Keep the nightly export one more quarter | No live write path to Doris until C12 is finished and tested | SRO, next quarterly |

Then the CAAT entry was updated: three scores moved (C05 and C11 up, C07 down), C23 dipped and recovered within the week, and each change came with the evidence behind it. The SRO noted that it was the first CAAT update they'd signed that came with reasons.

Not one minute was spent on R4, on R5's build pipeline controls, or on the controls nothing had touched. That's not cutting corners. That's where the corners weren't.
