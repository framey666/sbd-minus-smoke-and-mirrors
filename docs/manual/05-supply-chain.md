> **Unofficial. Not MOD or NCSC endorsed.** All examples are notional. Any resemblance to a real programme would be deeply alarming.

# Chapter 5: Supply chain, or you're only as good as your subcontractor's laptop

Almost nothing in Defence is built by Defence. The trebuchet's frame comes from a prime, its solar controller from a subcontractor, its firmware updates from a cloud service the prime rents from somebody else. Each of those organisations has people, systems and suppliers of its own. Any of them can let an attacker in.

ISN 2023/09 puts it bluntly: "the security of a capability will only be as good as the security requirements defined in the contract." That's the whole chapter in one sentence. If a requirement isn't in the contract, measurable and passed down the chain, you're relying on goodwill. Goodwill is lovely. It isn't a control.

This chapter is written for both sides of the fence. Delivery teams need to know what to ask for. Suppliers need to know what "good" looks like before they're asked, so they can answer once rather than forty times.

## What the policy says

ISN 2023/09 covers step 5 in paras 35 to 38. The Delivery Team Leader manages supplier risk through procurement and every relevant contract. The Commercial Officer makes sure the contract has clear through-life security requirements, breach terms and unencumbered return of data. [Appendix D](appendix-d-policy-notes.md#step-5-supply-chain) has the full table.

The ISN dates from 2023, and the supplier assurance schemes it mentions have moved on since. The short version is [below](#saq-csm-v4-and-dcc-in-brief); the long one is [Appendix E](appendix-e-supplier-schemes.md).

## Think of it like this

Back to the house extension. You choose a builder. You check they're a member of a reputable trade body, that they're insured, and that other people would hire them again. That tells you they run a decent business.

It doesn't tell you the wiring in *your* extension is safe. For that, you need the electrical certificate for this job, and ideally a look yourself before the plasterboard goes up.

And the builder will use subcontractors: an electrician, a plumber, a roofer. Your requirements need to reach them too. "Make it safe" won't. "Wired to current regulations, certificate issued before plastering" will.

The trade body membership is DCC. The electrical certificate is your Secure by Design evidence. You need both, and one doesn't replace the other.

## Two kinds of assurance

This is the distinction that clears up most of the confusion in supplier assurance.

| | Organisational assurance | Capability assurance |
|---|---|---|
| Question | Is this supplier a well-run, resilient organisation? | Is *this* capability, as built and supported by this supplier, secure? |
| Examples | DCC, Cyber Essentials, ISO/IEC 27001 certification | Secure by Design evidence: control tests, design reviews, configuration records |
| Assured | Once, for the organisation, renewed periodically | Per capability, through life |
| Covers | Governance, people, incident response, the supplier's own IT and operational resilience | The specific components, data flows, services and people that touch this capability |
| In the control set | Inherited evidence for the supplier's enterprise controls | Evidence for the capability-specific controls |

DCC, and the Supplier Assurance Questionnaire (SAQ) it may one day replace, are about the organisation. Neither is evidence that the firmware signing on your trebuchet works. That's exactly what they should be, and exactly why capability assurance still has to happen alongside them. Cyber Essentials sits underneath both: the National Cyber Action Plan expects all public sector suppliers to hold it or have equivalent controls.

## What you actually do

```mermaid
flowchart TB
    subgraph DT[DTL and Commercial]
        A1[Supplier evaluation<br/>at tender]
        A2[Contract clauses:<br/>DEFCONs, data return,<br/>evidence rights]
    end
    subgraph DTSL[DTSL]
        B1[Map the supply chain<br/>for this capability]
        B2[Rate suppliers by what<br/>they could do to your risks]
        B3[Write measurable<br/>requirements]
        B4[Judge the evidence,<br/>update the register]
    end
    subgraph SUP[Prime]
        C1[Evidence pack mapped<br/>to customer's index]
        C2[Flow requirements<br/>and SAL down]
    end
    subgraph SUB[Subcontractors and providers]
        D1[Meet flowed-down<br/>requirements, with evidence]
    end
    B1 --> B2 --> B3
    B3 --> A1
    B3 --> A2
    A2 --> C2 --> D1
    C1 --> B4
    D1 --> C1
    A1 --> C1
    B4 --> OUT([Step 6: Assure, verify, test])
```

### Step by step

**1. Map the supply chain for this capability.** Start from the boundary and data in your Chapter 1 context statement. Who builds each component? Who supports it? Who hosts it? Who has access to MOD data, or could change something that matters? Go at least one tier down: your prime's critical subcontractors and providers matter as much as your prime. A list will do; a diagram is better.

**2. Rate each supplier by what they could do to your risks.** Not every supplier needs the same scrutiny. Use the risk register. A supplier who could alter firing solutions or push firmware is critical. A supplier of paint is not, unless the paint is clever. Three levels (critical, significant, minor) are enough, and they decide how much evidence you ask for.

**3. Write measurable requirements.** This is where most supplier assurance succeeds or fails. Turn each relevant control from Chapter 4 into a requirement the supplier can meet and prove, with the verification attached:

| Vague | Measurable | Verified by |
|---|---|---|
| "Follow good security practice" | "Hold Cyber Essentials Plus, and DCC at the level stated in the contract, for the duration" | Certificate, scope statement, renewal dates |
| "Patch promptly" | "Critical patches on systems in scope within 14 days of release" | Monthly scan reports against the asset list |
| "Protect the signing key" | "Firmware signing key held in a hardware security module, two-person release, no single-person override" | Configuration evidence, audit log sample, witnessed release |
| "Report incidents" | "Notify the delivery team within 24 hours of any incident affecting MOD data or this capability" | Contract clause; tested in an exercise |
| "Return our data" | "All MOD data returned in an agreed format and deleted from supplier systems within 30 days of contract end, with a deletion statement" | Return and deletion certificate |

If a requirement can't be verified, it will become an argument. Rewrite it until it can.

**4. Flow it down, with the SAL.** The Security Aspects Letter tells a supplier what's sensitive. It's usually short and to the point, and it doesn't say how to protect anything. So the measurable requirements must travel down the chain alongside it, to every subcontractor that touches the sensitive aspects. "Flowdown" that consists of forwarding the SAL and nothing else isn't flowdown. Require your prime to flow requirements to its own suppliers, and to show you that it has.

**5. Put it in the contract.** Para 38 sets the floor: through-life requirements, DEFCON 658 or equivalent, termination and remedies for breach, and unencumbered return of data at the end. Add two things that make everything else work: a right to see evidence, and a duty to tell you about significant changes (new subcontractor, new hosting, new location) before they happen.

**6. Evaluate at tender.** Para 37c asks you to assess suppliers' security approach during tender. Ask bidders to show how they'll meet your requirements, mapped to your control index, and score the evidence, not the prose. A bidder who says "we are fully committed to security" and a bidder who says "here is our signing process, here is our last audit" are not the same bidder.

**7. Judge the evidence.** For organisational controls, accept certificates as inherited evidence, but read the scope. A DCC or ISO/IEC 27001 certificate covers what it says it covers. If the team and systems working on your capability sit outside that scope, the certificate tells you little about them. DCC's scope is the organisation and its business-critical operations, and suppliers are still working out what that means in practice. Ask the simple question: are the people, sites and systems that touch this capability inside the scope?

For capability-specific controls, you need capability-specific evidence: configuration records, test results, witnessed demonstrations, audit log samples. For cloud services, this is where the provider's half of the Chapter 4 Cloud Security Principles table is assessed. A provider's published response to the principles is a claim; certifications, independent audit reports and your own checks are the evidence.

**8. Update the register.** Some risks will be reduced by supplier controls. Some will be transferred to the supplier by contract; write that down, with the supplier as owner, and make sure they know. Some will turn out worse than you thought. Re-score, and tell the SRO about anything still outside appetite.

**9. Keep it live.** Supplier assurance isn't done at contract award. Agree how incidents will be handled together, how changes will be notified, and when evidence will be refreshed. NCSC's principles end with continuous improvement and building trust for a reason: the relationship is the control.

## SAQ, CSM v4 and DCC in brief

Suppliers prove themselves against Def Stan 05-138 under MOD's Cyber Security Model (CSM), now at version 4. MOD's risk assessment for each contract sets a level from 0 to 3, and the supplier answers an SAQ for that level, reviewed every year. DCC covers much the same ground, but it's certified once for the whole organisation, by an independent body.

At the time of writing, nothing public says a DCC certificate retires the SAQ on your contract, so expect to meet both. Treat both as organisational evidence, weight an audited certificate above a self-declaration, and read the scope of either. [Appendix E](appendix-e-supplier-schemes.md) has the dates, how a contract's level is set, and why "OFFICIAL-SENSITIVE means Level 2" is a myth. Check the current position before you write any of it into a contract.

### Answer once, reuse often

Even so, the same questions come round again and again. Primes send their own questionnaires to subcontractors, and other customers have theirs. The fix is the one from the rest of this book: map once, comply many.

- **Suppliers:** keep one evidence pack, organised by the index your customers use (NIST CSF for Defence), with Def Stan 05-138 and the Cloud Security Principles as mapped columns. Each entry points to real evidence. Answer every questionnaire from it, and offer your DCC certificate before anyone asks the organisational questions again.
- **Primes and delivery teams:** don't re-ask what DCC or an SAQ already answers. Spend your questions on the capability, and make each one trace to a risk on your register or a requirement in your contract.

A question that can't say what risk it addresses is, like a control that can't, waste.

## What you produce

| Artefact | What it is | Feeds |
|---|---|---|
| Supply chain map | Suppliers and subcontractors for this capability, at least two tiers, with what each touches | Supplier ratings, risk register |
| Supplier criticality ratings | Critical, significant or minor, based on the risks each could affect | How much evidence to ask for |
| Security requirements schedule | Measurable requirements, each with its verification | Contract, tender evaluation, flowdown, Chapter 6 |
| Contract security clauses | Para 38 clauses plus evidence rights and change notification | Commercial assurance through life |
| Supplier evidence record | For each supplier: organisational evidence (with scope checked) and capability evidence, judged | Control set, CAAT, risk register |
| Updated risk register | Supplier-related risks re-scored; transferred risks with supplier owners | SRO decisions, Chapter 6 |

## Good enough looks like

| Field | Good enough | Not yet |
|---|---|---|
| Supply chain map | Named suppliers and critical subcontractors, what each touches, dated | "Prime and its supply chain" |
| Criticality | Each supplier rated, with the risk IDs that drove the rating | Everyone treated the same |
| Requirements | Measurable, each with how it will be verified | "Supplier shall comply with good practice" |
| Flowdown | Requirements and SAL reach every subcontractor that touches sensitive aspects, with evidence that they have | SAL forwarded, nothing else |
| Certificates | Scope read and checked against the people and systems that touch the capability | Certificate filed, scope unread |
| Capability evidence | Specific evidence for each capability control the supplier holds | "Covered by our ISO certificate" |
| Transferred risks | Supplier named as owner, and the supplier knows | Assumed transferred |

## The trap

The commonest trap is the certificate as a blanket. The supplier holds a certificate, the certificate is filed, and every supplier-related control is marked "covered". Nobody reads the scope. Nobody notices that the team building your firmware works from a site the certificate doesn't cover, or that the certificate says nothing about how firmware is signed. The paperwork is complete and the risk is untouched.

The second trap is the unmeasurable contract. "The contractor shall implement appropriate security measures." Two years later there's an incident, and a long argument about what "appropriate" meant. Nobody wins that argument, least of all the capability.

The third is forwarding as flowdown: the SAL goes down the chain, the requirements don't, and the subcontractor building the most sensitive component has never seen them.

## For suppliers

You're the expert in your own organisation and product, so lead. Build the evidence pack before you're asked. Know your DCC scope, and say clearly whether the team and systems on this contract are inside it. If they're not, offer other evidence before the customer has to find the gap.

Push back on unmeasurable requirements, politely and early. A requirement you can measure is a requirement you can meet and prove, which protects you as much as the customer.

And flow requirements down to your own suppliers properly. Your customer's risk is now partly yours, and so is your subcontractor's laptop.

## Trebuchet corner

> **Notional example.** The trebuchet, its prime, subcontractor and cloud provider are entirely fictional, as are their certifications and the findings below.

**Supply chain map and ratings.**

| Supplier | Tier | Touches | Rating | Driven by |
|---|---|---|---|---|
| Prime | 1 | Frame, control unit, firmware, update service, fault logs | Critical | R1, R2, R4 |
| Cloud provider | 2 (prime's) | Hosts the update service and fault logs | Critical | R2, R4 |
| Solar controller subcontractor | 2 (prime's) | Solar controller hardware and firmware | Significant | R3 |
| Frame materials supplier | 2 (prime's) | Nanocarbon tubing | Minor | None: no data, no logic |

**Evidence judged.**

| Supplier | Organisational evidence | Capability evidence | Result |
|---|---|---|---|
| Prime | DCC Level 2; scope checked and covers the firmware team's site | Signing process reviewed, HSM configuration seen, audit log sample taken, one release witnessed | Finding: a "break-glass" single-person signing override existed for emergencies. Removed; replaced with a documented two-person emergency procedure |
| Cloud provider | ISO/IEC 27001 certificate; independent audit report; published response to the Cloud Security Principles | Prime's tenancy configuration reviewed against the Chapter 4 table | Provider's half of the 14 principles evidenced; no gaps found |
| Solar controller subcontractor | Cyber Essentials Plus; no DCC yet | SAL plus requirement: remote access disabled at build, shown at acceptance | Accepted, with the requirement flowed down by the prime and evidenced in Chapter 6 |
| Frame materials supplier | Cyber Essentials | None needed | Accepted |

**What happened to the risks.**

R2 (malicious firmware through the supplier's update service) was outside appetite at the end of Chapter 4, because control C5 depended on the prime. The review found and closed the single-person override, and the prime's signing process is now evidenced. On paper, R2 comes down to likelihood 1, within appetite once the Chapter 6 tests confirm the trebuchet rejects unsigned firmware. Part of R2 is now formally transferred: the prime owns the security of the signing process, by contract, and knows it.

R4 (MOD fault-log access with no owner, found by the Cloud Security Principles table) is closed by a contract requirement: a named MOD access list, maintained by the delivery team, reviewed quarterly, with the prime reporting every access monthly.

Notice what the DCC certificate did and didn't do. It covered the prime's organisational controls and saved a lot of questions. It said nothing about the break-glass override, which was the most important finding in the whole chapter. You only find those by looking at the thing itself.

### The goat, briefly

> **Notional example.** Fictional gateway, fictional streaming service, fictional goat.

The goat's music comes from a commercial streaming service over satellite. The regiment can't negotiate its terms, so flowdown is impossible. That's common with commodity services, and the answer is the one from Chapter 3: when you can't control the supplier, contain the connection. The gateway sits in its own segment, so whatever the streaming service gets up to, the worst outcome is the wrong music. The goat's view on that has not been sought.

### The drone, briefly

> **Notional example.** Fictional witch, fictional firm, fictional coven. Any resemblance to a real supplier would be very surprising indeed.

The drone squadron's most critical component is a person, employed by a firm of two. DCC and Cyber Essentials tell you about the firm's IT, which is a laptop and a kettle. They say nothing about the thing that matters.

So the team flowed down requirements that could be measured: vetting for the operator, a second qualified operator within twelve months, and any approach from a third party reported within 24 hours. The evidence wasn't a certificate. It was a training record, a vetting confirmation and the result of a deception test. When the critical component is a person, personnel security is supply chain security. The rest is in [worked example 5](worked-example-medium-system.md#step-5-supply-chain).

## Legacy lane

> **Already in service?** The original supplier may have changed hands, changed name or vanished, and the contract probably predates current security conditions. Find out who actually supports the system today and what the contract obliges them to do. Where onboarding needs evidence the contract never priced, raise it as a commercial question rather than hoping. Where nobody supports it any more, that's a knowledge risk for the register, and containment from Chapter 4 does the heavy lifting. See [The legacy lane](legacy-lane.md).

## Step 5 checkpoint

- Is there a supply chain map for this capability, at least two tiers deep?
- Is every supplier rated by the risks it could affect?
- Is every requirement measurable, with its verification, and flowed down with the SAL?
- Have certificate scopes been read and checked against who actually touches the capability?
- Is there capability-specific evidence for every capability control a supplier holds?
- Do transferred risks have supplier owners who know they own them?

If yes, you know who's building your capability and how far you can trust them, on evidence rather than reputation. Next: proving it all works.
