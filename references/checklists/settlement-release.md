# Settlement / Release (`SETTLEMENT`)

Covers settlement agreements, releases, disbursement statements, dismissals tied to settlement, and minor or incapacitated-person compromises. Agreements are not court documents (a dismissal order or minor-settlement petition is: add `general.md` court checks for those).

Source: the settlement review criteria, the pre-generation critical fields, and the Virginia settlement and release template notes of the source app. Rules/data as of the AttorneyOS snapshot, Nov 2026. Also load `general.md`.

**Document-class focus (source, agreements):** Check parties, obligations, consideration, scope of release, dates, signatures, ambiguous terms and missing provisions in context.

## Legal compliance (source criteria)

- [ ] All parties identified?
- [ ] Settlement amount clearly stated?
- [ ] Payment terms clearly stated?
- [ ] Release language present?
- [ ] Scope of release clearly defined?
- [ ] Liens addressed?
- [ ] Confidentiality clause, if applicable?
- [ ] Governing law stated?
- [ ] Signature lines for all parties?

## Factual accuracy (source criteria)

- [ ] Plaintiff name matches the case record?
- [ ] Defendant name matches the case record?
- [ ] Settlement amount consistent with the case notes?
- [ ] All parties correctly identified?
- [ ] Date of incident referenced correctly?

## Critical fields a draft must state (source pre-generation fields)

- [ ] Settlement amount.
- [ ] Payment terms (lump sum or structured).
- [ ] Release: settlement amount.
- [ ] Minor's compromise: settlement amount and the net amount to the minor after fees and costs.
- [ ] Dismissal: with or without prejudice.

## Virginia items `[VA]` (source template notes, verified 2026-09-21)

- [ ] `[VA]` Va. Code § 8.01-35.1 (including (A) and (D)): affects releases, other tortfeasors, and contribution. The release must identify what is actually settled; no automatic release of all persons or all unrelated claims.
- [ ] `[VA]` Va. Code § 38.2-2206(K) to (L): a UIM settlement on that statutory route needs special terms and execution. A generic release is not that instrument.
- [ ] `[VA]` RPC 1.2(a), 1.4, and 1.15: client authority, explanation to the client, and protected funds.
- [ ] `[VA]` Capacity and court-approval requirements checked. Minors, incapacitated claimants, estates, and statutory UIM settlements need tailored execution and approval.
- [ ] `[VA]` Confidentiality, indemnity, unknown-injury language, and dismissal triggers are negotiated, client-approved choices. Flag them if they appear without a sign of agreement.
- [ ] `[VA]` Payment received kept distinct from payment promised. No promise of a lienholder's release without authority.
- [ ] `[VA]` Notarization is not a universal requirement. Do not claim signed authority or receipt before it exists.

## Perspective notes

- **opponent:** (the other side's draft release) scope broader than the deal, releases of non-parties, indemnity and confidentiality the client did not approve, lien language shifting risk. Responses: proposed redlines to send back, not silent edits.
- **our_draft:** amount, payment terms, lien handling, release scope, capacity and approvals, client authority.
- **our_served:** (signed or sent) amendment or side-letter options, with "verify that the other party must consent".
