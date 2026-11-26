# Demand Letter (`DEMAND_LETTER`)

Covers settlement demand letters to an insurer or adjuster, including policy-limits demands. Letters are not court documents: skip caption and certificate-of-service checks.

Source: the demand-letter review criteria, the pre-generation critical fields, and the Virginia demand template notes of the source app. Rules/data as of the AttorneyOS snapshot, Nov 2026. Also load `general.md`.

**Document-class focus (source, anything else):** Identify the actual document type from its content, then review the accuracy, completeness, consistency, purpose and any applicable requirements of that type. Correspondence, spreadsheets, photos and other evidence should not be graded as pleadings.

## Letter compliance (source criteria)

- [ ] Letterhead present (attorney name, bar number, firm, address, phone, email)? (`[CA]` State Bar number; `[VA]` VSB number.)
- [ ] Date present?
- [ ] Recipient (insurer or adjuster) correctly identified?
- [ ] Claim number referenced?
- [ ] Date of loss referenced?
- [ ] Response deadline clearly stated?
- [ ] Attorney signature present?

## Content completeness (source criteria)

- [ ] Liability clearly established?
- [ ] Injuries described in detail?
- [ ] Medical treatment summarized?
- [ ] Medical specials stated (or noted as to be determined)?
- [ ] Property damage addressed?
- [ ] Lost wages addressed (or noted as not applicable)?
- [ ] Pain and suffering addressed?
- [ ] Demand amount clearly stated?
- [ ] Settlement deadline clearly stated?

## Factual accuracy (source criteria)

- [ ] Client name matches the plaintiff or claimant?
- [ ] Defendant or insured name matches the case record?
- [ ] Date of loss correct?
- [ ] Accident description consistent with the case record?
- [ ] Injury description consistent with the medical records in the file?
- [ ] Medical providers mentioned consistent with the records?
- [ ] Dollar amounts consistent with the medical bills in the file?
- [ ] Insurance company and adjuster name correct?
- [ ] Claim number correct?

## Flag (source criteria)

- Any facts that contradict the medical records.
- Any dollar amounts that do not match the case file.
- Injuries that appear in the medical records but are missing from the letter.
- Statute of limitations issues. (State a period only if the user supplies it.)

## Critical fields a draft must state (source pre-generation fields)

- [ ] Demand amount.
- [ ] Response deadline (for example, 30 days).
- [ ] Adjuster name and insurance company.
- [ ] Claim number.
- [ ] Policy-limits demand: the policy-limits amount if known, and the response deadline.

## Virginia items `[VA]` (source template notes, verified 2026-09-21)

- [ ] `[VA]` The client controls settlement decisions. Virginia RPC 1.2(a). Every amount and offer needs actual client authority.
- [ ] `[VA]` Compromise-evidence protection is conditional. A "for settlement purposes only" heading does not create blanket confidentiality or privilege. Rule 2:408.
- [ ] `[VA]` The letter should not claim a generic statutory response deadline, a mandatory release, a waiver of other coverage, or an automatic bad-faith consequence. The response deadline is a business deadline unless a specific statute applies.
- [ ] `[VA]` Every amount, attachment, future-care claim, permanent-impairment claim, and wage-loss claim needs support in the file.

## Perspective notes

- **opponent:** (a demand received from the other side, for example in a subrogation or counterclaim matter) unsupported amounts, injuries not in the records, deadline pressure without legal basis.
- **our_draft:** match every number to the bills, add missing injuries and categories, confirm client authority, use a business deadline.
- **our_served:** a correcting or supplemental letter, with "verify client authority before any change to the demand".
