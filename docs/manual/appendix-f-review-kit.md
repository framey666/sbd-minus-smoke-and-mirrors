> **Unofficial. Not MOD or NCSC endorsed.** All examples are notional. Any resemblance to a real programme would be deeply alarming.

# Appendix F: The quarterly review kit

[Chapter 7](07-through-life.md#the-quarterly-review-that-isnt-lip-service) explains why the quarterly review should look at what changed, not at the whole capability. This is the kit for running one: what to bring, what to ask, what comes out, and when not to wait for it. Copy the trigger and escalation tables into your SMP and change the numbers to suit. [Worked example 6](worked-example-first-review.md) shows it in use.

## The six inputs

The DTSL builds a short change pack before the meeting. If the automation in Chapter 7 is in place, most of it assembles itself. Each input tells the review which risks to look at, and which to leave alone.

| Input | Where it comes from | What it changes in the review |
|---|---|---|
| New or changed threats | Threat reporting, NCSC advisories, incidents at similar capabilities, new techniques against the attack routes in the threat model | Recheck the likelihood of the risks on those routes |
| Changes to the system | Change impact records since last time (Chapter 7, point 4) | Confirm the significant ones went back to step 2; check nothing slipped through as "minor" |
| Findings | Vulnerability scans, ITHC, audits, supplier notifications | Trace each one to a risk; any that trace to none mean the threat model has a gap |
| Incidents and near misses | Your own SOC and service desk | Did the controls on that route work? A control that worked in anger is the best evidence you'll get |
| Stale evidence | Controls whose newest evidence is older than one review cycle | Under [rule 2 of the rubric](08-measuring-it.md#four-rules-that-stop-the-drift), anything at 3 or above drops a level until refreshed |
| Risks on the move | Acceptances reaching their expiry date, residual risk drifting towards the edge of appetite, out-of-service date changes, supplier changes | These are the SRO's decisions coming due. Get them on the table early |

If an input is empty, write "checked, nothing" against it and name the source. "Nothing changed" is an answer. "Nobody looked" isn't, and the record should make it obvious which one you've got.

## The thirty minutes

Chaired by the in-service DTSL. In the room (or on the call): the Capability Owner or their deputy, the supplier's service manager, and whoever runs operations or the SOC. The SRO doesn't usually attend. They get one page afterwards, and that page is the point of the meeting.

| Minutes | Item | The question | What comes out |
|---|---|---|---|
| 0 to 5 | Last time's actions | Closed, with evidence? Or just closed? | Actions closed or carried, with reasons |
| 5 to 15 | Walk the change pack | For each item: which risk does it touch? | A short list of affected risks. Everything else is untouched and stays that way |
| 15 to 22 | Rescore what moved | Using the [Chapter 8 rubric](08-measuring-it.md#the-rubric): what does the evidence say now? | Updated control scores and residual risks, for the affected risks only |
| 22 to 27 | The gap list | Which controls are below target, which risk does each touch, and is what's left inside appetite? | The gap list from the [SRO brief](08-measuring-it.md#what-to-ask-for), refreshed |
| 27 to 30 | Decide and escalate | Does anything need the SRO, or another capability's owner? | Escalations, actions with owners and dates, and any new triggers |

If the change pack is empty and no acceptance is due, skip to the last item. Ten minutes, recorded, done. That's a good review, not a lazy one.

Two health checks stop the short version becoming the only version. If a capability reports "nothing changed" four quarters running, suspect the inputs, not the capability: somebody has stopped feeding the change pack. And if the gap list never has anything on it, check the targets. Targets set [from risk](08-measuring-it.md#targets-from-risk-not-habit) usually leave a few honest gaps in a living system.

## What comes out

| Output | Goes to | Good enough |
|---|---|---|
| Review record | File, and the CAAT entry | Each input named, with "checked, nothing" or what was found |
| Updated risk register | Everyone who uses it | Only the affected risks touched, each with the reason |
| Gap list | SRO | One line per control below target: risk, residual, action, owner, date |
| SRO decision | Review record, CAAT, contract where needed | One of: endorse, fund the fix, accept for a stated period, or change how the capability is used |
| CAAT update | Central register | Scores that moved, and the evidence that moved them |

## Events that trigger a review

When a trigger fires, the review happens then. The calendar only catches what no trigger caught.

| Event | How you hear about it | Review by | What the review asks |
|---|---|---|---|
| A vulnerability in a component you use is being exploited | NCSC alerts, supplier notices, scans matched against your component list | Days for a component on an impact 5 attack route; within two weeks otherwise | Are we exposed? Which risk does it touch? Does the control on that route still hold? |
| A threat change on one of your attack routes | Threat reporting, the Cyber Security Assessor, incidents at similar capabilities | Within two weeks; now if it's being actively used (see escalation below) | Has the likelihood of the risks on that route changed? |
| An incident or near miss | Your own SOC and service desk | Within a week of closing it | Did the controls on that route work? What would have stopped it sooner? |
| A significant change | The change check (Chapter 7, point 4) | Before it goes live | Back to step 2, at the right weight |
| A finding on a top risk | Scans, ITHC, audit | Within two weeks | Does the control still work as stated? Does the residual move? |
| A supplier change | Supplier notification, as the contract requires (Chapter 5) | Before the change takes effect, where the contract allows | Who now holds which controls, and on what evidence? |

The times are a starting point. Set your own in the SMP, from the impact of the risks each event can touch, the same way [Chapter 8 sets targets](08-measuring-it.md#targets-from-risk-not-habit).

A triggered review is small. It looks only at the risks the event touches, uses the same rubric, and gets recorded in the same format as the quarterly. If a triggered review lands within a few weeks of the quarterly and covers the whole change pack, it counts as that quarter's review. One that covers a single risk doesn't: the next quarterly still happens, and starts by checking the triggered review's actions.

Watch the ratio over a year. A capability with four calendar reviews and no triggered ones either lives a very quiet life or has triggers that aren't wired to anything. The [trebuchet's first year](07-through-life.md#trebuchet-corner) had a triggered review in Q2, four hours after a chipset vulnerability was published, and a significant change in Q3. That's about right for something that's out in the world.

## When to escalate

Some things shouldn't wait for the next meeting, and some shouldn't stop at the DTSL. Write these into the SMP so nobody has to argue about them on the day.

| Trigger | Goes to | By when |
|---|---|---|
| A residual risk is now outside appetite | SRO | Before the CAAT update is endorsed |
| A risk acceptance expires within the next quarter | SRO | At this review, so there's time to fix or renew |
| A capable threat is actively using one of your attack routes | SRO, and operations | Now, out of cycle. Don't wait for the meeting |
| Evidence for a control on an impact 5 risk has been stale for two cycles | SRO | At this review. It's a quiet way of not knowing |
| The supplier has missed the agreed patch time twice | Commercial lead | At this review. That's a contract conversation |
| A significant change | Back to step 2 | Before the change goes live |
| A risk you hold lands on another capability | That capability's owner | At this review. Tell them; don't assume |
