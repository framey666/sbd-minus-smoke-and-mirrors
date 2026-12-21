> **Unofficial. Not MOD or NCSC endorsed.** All examples are notional. Any resemblance to a real programme would be deeply alarming.

# Appendix E: SAQ, CSM v4 and DCC

[Chapter 5](05-supply-chain.md) covers what to ask suppliers for and how to judge it. This page covers the machinery around that: which supplier assurance scheme applies, what changed, and how a contract gets its level. It lives back here because it dates faster than anything else in the book. This is the position in December 2026, so check it before you write any of it into a contract.

## The schemes

Under the Cyber Security Model (CSM, which ISN 2023/09 still calls the DCPP processes), suppliers prove themselves against Def Stan 05-138 with a Supplier Assurance Questionnaire (SAQ). MOD runs a risk assessment for each contract, which sets its Cyber Risk Profile. The supplier answers the SAQ for that profile and agrees a remediation plan for any gaps. It's self-declared, and it's repeated contract by contract, so a supplier with twenty MOD contracts can answer much the same questions twenty times.

The CSM has had an eventful couple of years, with interim procedures coming and going. If you'd lost track of which one you were meant to be on, you weren't alone. [ISN 2025/07](https://assets.publishing.service.gov.uk/media/692870469c1eda2cdf034210/ISN_2025-07_Implementation_of_CSM_v4.pdf) (26 November 2025) tidied it up. From 3 December 2025:

| What | What the notice says |
|---|---|
| New contracts | New risk assessments, and the SAQs issued from them, go through the CSM v4 tooling on GOV.UK. Start from MOD's [Cyber Security Model guidance](https://www.gov.uk/guidance/cyber-security-model), which links the supplier tool |
| Existing DEFCON 658 contracts | The annual SAQ review is back, due on each contract's anniversary. Get the contract's CSM v4 Cyber Risk Profile and Risk Assessment Reference (RAR) before then, and ask the delivery team or buyer if you don't have one |
| The standard | Work to Def Stan 05-138 Issue 4. For its first year (FY2025/26), MOD project teams were asked to allow for Issue 4's tougher organisational resilience requirements when setting remediation timescales |

That first-year allowance was about timescales, not standards. Issue 4 applied in full; teams were simply asked to be realistic about how fast suppliers could close the new gaps. If your remediation plan was agreed in that window, don't assume the same generosity at the next anniversary.

Alongside the CSM sits Defence Cyber Certification (DCC), delivered through IASME. The National Cyber Action Plan (December 2026) commits government to driving its adoption, and asks defence suppliers to engage with it and progress to the level that suits their organisation and their contracts. At the time of writing, DCC isn't contractually mandated and the plan gives no deadline.

## Will DCC replace the SAQ?

It may, as DCC matures. MOD describes DCC as one organisational certification "replacing multiple assurance requirements", with Levels 0 to 3 that line up with the 05-138 levels, and its CSM guidance now calls DCC the primary organisational mechanism. The guidance was rewritten in December 2026 and the supplier responses in the tool were cut right down, which tells you the direction of travel. But nothing public at the time of writing says a DCC certificate retires the SAQ on your contract, and ISN 2025/07 doesn't mention DCC at all. Until something does, expect both.

If DCC does take over, two things change, and one doesn't:

| | SAQ under the CSM | DCC |
|---|---|---|
| Who says it's true | The supplier, self-declared | An independent certifying body, by audit |
| How often | Per contract, reviewed annually | Once for the organisation, renewed periodically |
| What it covers | The supplier organisation against 05-138 | The supplier organisation and its business-critical operations against 05-138 |

What doesn't change is the level it works at. Both the SAQ and DCC assure the *organisation*. Neither was ever evidence that a specific capability is secure. So a move from SAQ to DCC would be good news for suppliers, who'd answer once instead of many times, and for delivery teams, who'd get audited evidence instead of a self-declaration. It wouldn't remove the capability evidence Chapter 5 asks for.

For now, some contracts carry an SAQ, some suppliers hold DCC, and plenty will have both. Treat both as organisational evidence. Weight an audited certificate above a self-declaration, and read the scope of either.

## How your level is set

Def Stan 05-138 Issue 4 (May 2024) has four levels, and each includes the controls of the one below:

| Level | Assessed risk | Controls |
|---|---|---|
| Level 0, Basic | Very low | 3 |
| Level 1, Foundational | Low to moderate | 101 |
| Level 2, Advanced | High | 139 |
| Level 3, Expert | Substantial | 144 |

These replaced the five profiles of the previous issue (N/A, Very Low, Low, Moderate and High), and the two scales don't line up. A "Moderate" under the old scheme isn't a Level 2, and evidence mapped to an old profile doesn't simply carry across. If a contract still quotes an old profile, ask the buyer for the Issue 4 level.

The level is set per contract by MOD's Cyber Security Model risk assessment (CSM v4 since December 2025), and the buyer normally states it at tender. The published workflow for that assessment lists its inputs: whether the supplier holds, creates or accesses MOD identifiable information; how attractive a target the contract is; the impact of losing confidentiality, integrity or availability; the highest classification involved; and how much personal data there is. How those answers are scored into a level isn't published.

> **Myth: "OFFICIAL-SENSITIVE means Level 2."** Classification is one input among several, not the answer. A contract with a little OFFICIAL-SENSITIVE information and low impact could come out at Level 1. An OFFICIAL contract that's an attractive, high-impact target could come out at Level 2. (Because the scoring isn't public, treat those examples as illustrations, not rules.) If you want to know why a contract got its level, ask for the risk assessment reference and the reasoning, rather than guessing from the marking.

Two limits are worth knowing. 05-138 covers the supplier's enterprise environment, not your capability. And clause 1.4 lets a contract add requirements on top, for example through the Security Aspects Letter. Information above OFFICIAL brings its own separate requirements, which are outside the scope of this book.
