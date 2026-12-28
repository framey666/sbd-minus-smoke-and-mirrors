> **Unofficial. Not MOD or NCSC endorsed.** All examples are notional. Any resemblance to a real programme would be deeply alarming.

# Glossary

Defence runs on acronyms, and security runs on more of them. Here's every one this book uses, in plain words. Where a term has an official definition, that wins: these are here to get you through the sentence, not to settle an argument.

| Term | What it means | Where it comes up |
|---|---|---|
| 05-138 | See *Def Stan 05-138* | |
| Accreditation | The old way: an accreditor looked at your system, accepted the risk on the organisation's behalf and let you into service. Replaced in MOD by Secure by Design | Introduction |
| Appetite (risk appetite) | How much risk the SRO is willing to accept, per type of harm, written in plain words. Everything else is scored against it | Chapters 1, 3, 8 |
| Artefact | A document, record or other piece of evidence the process produces. Fewer, better artefacts beat more | Throughout |
| ATLAS | MITRE ATLAS: a catalogue of attacks on AI and machine learning systems, in the style of ATT&CK | Chapter 3 (the drone), worked example 5 |
| ATT&CK | MITRE's catalogue of real attacker techniques, used to sequence attacks in threat models and test scopes | Chapter 3 |
| AtO | Authorisation to Operate: the decision that a capability can go live, with the risks known and accepted | Chapters 6, 8 |
| BC/DR | Business continuity and disaster recovery: how the capability keeps going, or gets going again, after something bad happens | Chapters 4, 6 |
| CADMID/T | The MOD equipment lifecycle: Concept, Assessment, Demonstration, Manufacture, In-service, Disposal (T for Termination, in the IT variant) | Introduction, Chapter 7 |
| CAAT | Cyber Activity and Assurance Tracker: MOD's tool for recording Secure by Design activity and maturity scores. It records what you say; it doesn't check it | Chapters 1, 6, 7, 8 |
| CAF | NCSC's Cyber Assessment Framework: outcomes judged achieved, partially achieved or not achieved | Appendices B and D |
| Capability | The thing being delivered: a system, a service, a piece of equipment, or all three | Throughout |
| CESG | The information assurance arm of GCHQ, which wrote IS1 and IS2. Became part of NCSC in October 2016 | Introduction |
| CHECK | NCSC's scheme for approved penetration testing companies. MOD ITHCs use CHECK providers or specialist military units | Chapter 6 |
| CIA | Confidentiality, integrity and availability: the three ways data or a system can be harmed | Chapter 3 |
| CMMI | Capability Maturity Model Integration: where most people's idea of maturity levels comes from. This book's levels borrow the idea, not the model | Chapter 8 |
| Context statement | One page saying what the capability is for, where its edges are, what data it holds, who's involved and what it depends on | Chapter 1 |
| Control | Something that reduces a risk: a technical measure, a process or a person doing a job. Every control should trace to a risk or a requirement | Chapter 4 |
| COTS | Commercial off-the-shelf: a product you buy rather than build | Appendix C |
| CRP | Cyber Risk Profile: the Def Stan 05-138 level (0 to 3) a contract requires, set by MOD's risk assessment for that contract | Chapter 5, Appendix E |
| CSA | Cyber Security Assessor: the CyDR role that independently assesses delivery teams' adherence to Secure by Design, receives test findings for pan-Defence analysis, and replaced the old CyDR and TLB accreditor roles (ISN 2023/09) | Chapter 6 |
| CSF | NIST Cybersecurity Framework. This book indexes to CSF 2.0, with 1.1 alongside. [The Introduction explains why](00-introduction.md#why-csf-20-when-caat-looks-like-11) | Introduction, Appendices |
| CSM | Cyber Security Model: MOD's process for setting a contract's Cyber Risk Profile and assuring suppliers against it. Version 4 reinstated by ISN 2025/07 from 3 December 2025 | Chapter 5, Appendix E |
| CSPs | NCSC's 14 Cloud Security Principles, used in this book as a shared responsibility checklist | Chapters 1, 2, 4, 5 |
| CyDR | Directorate of Cyber Defence and Risk, in Defence Digital. Where capabilities are registered, and the contact for the Cyber Security Model. Name as given in ISN 2025/07; some older GOV.UK pages say "Cyber Defence and Resilience" | Chapter 1, Chapter 5 |
| CySAAS | Cyber Security Assessment & Advisory Services, in CyDR: home of the Cyber Security Assessors, who took over from the old accreditors. Name as given on GOV.UK's CyDR page | Chapter 6 |
| DART | The assurance tool before CAAT. Records were migrated across | Legacy lane |
| DCC | Defence Cyber Certification: a supplier's organisation-wide cyber certification, delivered through IASME, Levels 0 to 3 | Chapter 5, Appendix E |
| DCPP | Defence Cyber Protection Partnership: the earlier MOD and industry scheme behind Def Stan 05-138 and the SAQ. Its processes now run as the Cyber Security Model | Chapter 5, Appendix E |
| Def Stan 05-138 | MOD's cyber security standard for suppliers. Issue 4 sets controls at Levels 0 to 3 | Chapter 5, Appendices |
| DEFCON | A standard MOD contract condition, such as DEFCON 658 (cyber) | Chapter 5 |
| DLOD | Defence Lines of Development: training, equipment, personnel, information, concepts and doctrine, organisation, infrastructure, logistics, plus interoperability. Security touches all of them | Chapter 7 |
| DPIA | Data Protection Impact Assessment, required when personal data is processed in risky ways | Chapter 3 |
| DTL | Delivery Team Leader: runs the delivery team and carries much of the ISN's responsibility | Throughout |
| DTSL | Delivery Team Security Lead: the person who actually does most of what this book describes | Throughout |
| Evidence test | One thing you can show, or can't. The book's 67 tests are in Appendix A | Chapter 8, Appendix A |
| GSCP | Government Security Classifications Policy: the scheme that defines OFFICIAL and the other markings | Chapter 5, Appendix E |
| HLD / LLD | High-level and low-level design documents | Appendix C |
| HSM | Hardware security module: a tamper-resistant box for keeping keys safe | Chapters 4, 8 |
| IASME | The organisation that runs Cyber Essentials and DCC certification | Chapter 5, Appendix E |
| Inherited control | A control provided by someone else (the enterprise, a cloud provider, a supplier) that your capability relies on. You still need their evidence | Chapter 4 |
| IS1 and IS2 | HMG IA Standards No. 1 and No. 2: the old CESG risk assessment and risk treatment standards behind accreditation. Formally deprecated | Introduction, Chapter 1 |
| ISMS | Information security management system, as in ISO/IEC 27001 | Chapter 4 |
| ISN 2023/09 | MOD's Industry Security Notice *Secure by Design Requirements*, July 2023: the public, paragraph-numbered source this book quotes | Every step chapter |
| ITHC | IT Health Check: vulnerability assessment, configuration review and penetration testing, usually by a CHECK provider | Chapters 6, 7 |
| JSP 440 Leaflet 5C | The MOD policy leaflet that mandates Secure by Design | Introduction |
| Legacy lane | This book's route for capabilities already in service before Secure by Design | Legacy lane chapter |
| Lens | A way of looking at the one set of tests through a particular framework. See Appendix B | Appendix B |
| Lines of assessment | First line: the delivery team and SRO. Second line: CyDR assessment of selected projects (public). Third line: independent assessment for high-threat cases or on request (the author's experience; confirm it locally) | Chapter 6 |
| Maturity level | In this book, the highest evidence test a control passes, 0 to 4 | Chapter 8 |
| MFA | Multi-factor authentication | Chapters 3, 4, worked examples |
| NCSC | National Cyber Security Centre, part of GCHQ. Opened 3 October 2016, bringing together CESG, CERT-UK and other bodies | Throughout |
| NIST | US National Institute of Standards and Technology, publisher of CSF and the SP 800 series | Throughout |
| OSD | Out-of-service date: when the capability is planned to leave service. Matters a lot in the legacy lane | Chapter 7, Legacy lane |
| Platform baseline | The agreed secure settings for one type of component, named and versioned. Not the same as a control baseline, which is a starting set of controls | Chapters 4, 7 |
| Principle | One of the ten cross-government Secure by Design principles from the Cabinet Office, such as *adopt a risk-driven approach*. Not to be confused with a *step* | Introduction, Appendix C |
| RACI | Responsible, accountable, consulted, informed: who does what for an activity | Appendix C |
| Residual risk | The risk left after controls, which the SRO accepts or doesn't | Chapter 3 |
| RMF | NIST Risk Management Framework (SP 800-37). Its *Prepare* step is where MOD's foundation questions come from | Introduction, Chapter 8 |
| Run team | Whoever keeps the capability working once the project has gone home: IT support, operations, the service desk, the SOC | Chapters 1, 2, 7 |
| SAL | Security Aspects Letter: tells a supplier what's sensitive about a contract. It doesn't say how to protect it, so requirements must go with it | Chapter 5 |
| SAQ | Supplier Assurance Questionnaire: the self-declared, per-contract evidence against Def Stan 05-138 under the Cyber Security Model. Live, with annual review, under ISN 2025/07. May be replaced as DCC matures | Chapter 5, Appendix E |
| SbD | Secure by Design | Everywhere |
| SIEM | Security information and event management: the tooling that gathers logs and raises alerts | Appendix C |
| SMP | Security Management Plan: who does what, how risk is judged, which control index, when you'll review | Chapter 2 |
| SOC | Security operations centre: the people who watch the alerts and respond | Chapter 7, Appendix C |
| SPANNER | The notional equipment maintenance tracker in the worked examples. Entirely made up | Worked examples |
| SRO | Senior Responsible Owner: accountable for the capability, including its cyber risk. Usually double-hatted | Throughout |
| Statement of assurance | The SRO's endorsement of a CAAT report. Only endorsed reports go to major milestones | Chapter 8 |
| Step | One of MOD's seven Secure by Design stages, 1 Context to 7 Through-life. Officially they're MOD's seven principles; this book deliberately says *steps*, because they work better as lifecycle stages and to avoid confusion with the Cabinet Office's ten. [The Introduction explains](00-introduction.md#why-i-say-steps-when-mod-says-principles). The numbers match | Introduction |
| STRIDE | Spoofing, tampering, repudiation, information disclosure, denial of service, elevation of privilege: a prompt list for finding threats along data flows | Chapter 3, worked example 1 |
| Threat model | A picture of how an attacker would go after the things that matter, and where | Chapter 3 |
| TLB | Top Level Budget: a major MOD budget area, such as a front-line command | Chapter 3 |
