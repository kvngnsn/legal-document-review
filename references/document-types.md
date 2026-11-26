# Document types and checklists

Identify the type from the document's **content** first: its title, caption, opening words, and what it asks for. Use the file name only as a hint. The source app matched file names, which fails on names like "scan_0412.pdf" and on substrings ("nod" inside another word). If a file holds two documents (a notice plus a subpoena, answers plus objections), review each part with its own checklist.

Always load `checklists/general.md` as well. It holds the default checks and the generated-draft checks that apply to every type.

## Type index

The type keys and labels are the source's (`reviewCriteria`). "Source criteria" means the source had a type-specific checklist. "Default + focus" means the source fell back to its default checklist plus a document-class focus. For those, this skill adds the Virginia template notes from the source where they exist.

| Key | Label | Checklist | Source criteria | File-name hints (source order) |
|---|---|---|---|---|
| `COMPLAINT` | Complaint | `checklists/complaint.md` | yes | complaint, amended complaint |
| (none) | Answer | `checklists/answer.md` | default + focus | answer |
| `INTAKE_FORM` | Intake Form | `checklists/intake-form.md` | yes | intake |
| `RETAINER` | Retainer Agreement | `checklists/retainer.md` | yes | retainer, fee agreement |
| `DEMAND_LETTER` | Demand Letter | `checklists/demand-letter.md` | yes | demand (not "policy"); policy + limit |
| `INTERROGATORIES` | Interrogatories | `checklists/interrogatories.md` | yes | interrogator |
| `RFP` | Request for Production | `checklists/requests-for-production.md` | yes | rfp, request for production |
| `RFA` | Request for Admissions | `checklists/requests-for-admission.md` | yes | rfa, request for admission |
| (none) | Discovery responses | `checklists/discovery-responses.md` | default + focus | answers to interrogatories, responses to requests |
| `NOD` | Notice of Deposition | `checklists/deposition-notice.md` | yes | depo, notice of deposition, nod |
| `SUBPOENA` | Subpoena | `checklists/subpoena.md` | default + focus | subpoena |
| `MOTION` | Motion | `checklists/motion.md` | yes | motion, msj, compel, limine, trial brief |
| `SETTLEMENT` | Settlement / Release | `checklists/settlement-release.md` | yes | release, settlement, disbursement, dismissal, minor, compromise |
| `SUMMONS` | Summons | `checklists/general.md` | default | summons |
| `COVERSHEET` | Cover Sheet | `checklists/general.md` | default | coversheet, cover sheet |
| `AUTHORIZATION` | HIPAA Authorization | `checklists/hipaa-authorization.md` | yes | hipaa, authorization |
| `REP_LETTER` | Representation Letter | `checklists/representation-letter.md` | yes | representation, rep letter, rep- |
| `PRESERVATION_LETTER` | Preservation Letter | `checklists/preservation-letter.md` | yes | preservation, spoliation |
| `LIEN_NOTICE` | Lien Notice | `checklists/general.md` | default | lien, medicare, medpay, erisa |
| `GOVT_CLAIM` | Government Claim | `checklists/government-claim.md` | yes | government, tort claim, ftca, gc- |
| `APPEAL` | Appeal | `checklists/general.md` | default | appeal, appellate |
| `POST_JUDGMENT` | Post-Judgment | `checklists/general.md` | default | judgment, abstract, writ |
| `OTHER` | Legal Document | `checklists/general.md` | default | (anything else) |
| (evidence) | Medical records, bills, invoices, testimony, agreements, correspondence | `checklists/evidence.md` | focus only | medical, treatment, hospital, clinical, invoice, bill, cost, receipt, deposition transcript, contract, agreement |

Order matters in the source matcher: "settlement demand" matched `DEMAND_LETTER` before `SETTLEMENT`, and "deposition" matched `NOD` before `MOTION`. A deposition **transcript** is testimony, not a notice. Use `checklists/evidence.md` for it.

## Document-class focus (source text, applies to every perspective)

The source added one focus paragraph to every review based on the document's class. Each checklist repeats the paragraph that applies to it. The full set:

| Class | Focus |
|---|---|
| Medical | Check chronology, patient/provider identity, missing pages, inconsistent dates, reported symptoms and treatment, and contradictions. Do not diagnose or infer causation absent source support. |
| Invoices/bills | Check amounts, arithmetic, duplicate charges, service dates, payee, payment status, missing support and consistency. Do not invent payments or call a charge fraudulent without evidence. |
| Discovery | Check scope, numbering, definitions, responsiveness, omissions, inconsistent answers, objections, service information and possible deadlines. Distinguish requests from responses. |
| Testimony | Identify contradictions, qualifications, admissions, missing context and follow-up questions with page/line references when present. |
| Court documents | Check claims/defenses, elements, requested relief, factual/legal support, citations, captions, signatures and applicable court requirements. For orders, identify obligations and ambiguities rather than treating them as drafts. |
| Agreements | Check parties, obligations, consideration, scope of release, dates, signatures, ambiguous terms and missing provisions in context. |
| Anything else | Identify the actual document type from its content, then review the accuracy, completeness, consistency, purpose and any applicable requirements of that type. Correspondence, spreadsheets, photos and other evidence should not be graded as pleadings. For images, limit findings to available extracted text. |

The source matched classes in this order: medical, invoices, discovery (discovery, interrogator, production, admission, subpoena), testimony (deposition, transcript), court documents (complaint, answer, pleading, motion, brief, court, order), agreements (contract, agreement, release, settlement). A deposition **notice** therefore got the discovery focus.

## Jurisdiction labels

The source app was Virginia-first, with partial Maryland, DC, and California support. Its type checklists mix in California items (it began with a California complaint form). Every jurisdiction-specific item in these checklists is labeled:

- `[VA]` Virginia. Most come from the source's Virginia template notes (verified September 21, 2026) and its copy of the Rules of the Supreme Court of Virginia (retrieved October 15, 2026).
- `[CA]` California. From the source's type checklists. These were not re-verified in the source.
- `[MD]`, `[DC]` Maryland, District of Columbia. A few deadline items only.

Unlabeled items apply everywhere. Apply a labeled item only when the matter is in that jurisdiction. Every labeled item is "verify current text".

## Party labels

Use the party labels that fit the matter type. They come from the source's party-label table:

| Matter type | Party 1 | Party 2 |
|---|---|---|
| Personal injury, commercial, IP, real estate, partnership disputes | Plaintiff | Defendant |
| Workers' compensation | Claimant | Employer |
| Employment dispute | Employee | Employer |
| Collections | Creditor | Debtor |
| Criminal defense | Defendant | Prosecution |
| Expungement | Petitioner | State |
| Asylum, visa, green card, naturalization, DACA | Applicant | USCIS |
| Deportation defense | Respondent | DHS |
| Family petition | Petitioner | Beneficiary |
| Divorce, custody, support, adoption, will contest | Petitioner | Respondent |
| Probate administration | Executor | Beneficiary |
| Trust dispute | Petitioner | Trustee |
| Guardianship | Petitioner | Ward |
| Bankruptcy | Debtor | Creditor |

The checklists are written for civil personal-injury litigation. For other matter types, use the general checklist and the document-class focus, and say in the limits that the type checklist is PI-oriented.

## Optional exemplars

If the user supplies approved examples of the same document type (for instance, the firm's prior notices), compare structure and required sections against them. The source ranked exemplars in this order: same jurisdiction, then a regional neighbor (it treated Maryland, DC, and Virginia as close enough to share examples), then general examples. An exemplar shows house practice. It is not authority, so never cite it as a rule.
