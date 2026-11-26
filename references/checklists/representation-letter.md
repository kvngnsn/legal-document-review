# Representation Letter (`REP_LETTER`)

Covers a letter of representation to an insurer (the adverse carrier or the client's own carrier). A client-facing engagement confirmation is noted at the end. Letters are not court documents: skip caption and certificate-of-service checks.

Source: the representation-letter review criteria and the Virginia representation template notes of the source app. Rules/data as of the AttorneyOS snapshot, Nov 2026. Also load `general.md`.

## Letter compliance (source criteria)

- [ ] Letterhead present?
- [ ] Date present?
- [ ] Recipient correctly identified (insurer name, adjuster, address)?
- [ ] Claim number referenced?
- [ ] Date of loss referenced?
- [ ] Attorney name and bar number present?
- [ ] Firm contact information present?
- [ ] Direction to communicate only with counsel going forward?
- [ ] Request for insurance information?
- [ ] Signature present?

## Factual accuracy (source criteria)

- [ ] Client name correct?
- [ ] Defendant or insurer name correct?
- [ ] Claim number correct?
- [ ] Date of loss correct?
- [ ] Attorney bar number correct for the jurisdiction?

## Virginia items `[VA]` (source template notes, verified 2026-09-21)

Letter to the adverse insurer:

- [ ] `[VA]` Va. Code § 8.01-417(C): an attorney must give written notice of representation before invoking the pre-suit motor-vehicle insurance disclosure mechanism. This notice is not itself a complete statutory policy-limits request; do not claim the insurer has a statutory deadline to answer it.
- [ ] `[VA]` Representation, the insured's identity, and authority to disclose client information confirmed. The letter creates no lien, assignment, or settlement authority.

Letter to the client's own insurer:

- [ ] `[VA]` RPC 1.2, 1.4, and 4.1: accurate notice within actual authority.
- [ ] `[VA]` Va. Code § 38.2-2206 may apply to UM/UIM coverage. It does not make every first-party claim a UM claim.
- [ ] `[VA]` Do not promise that routing communications to counsel suspends the client's cooperation duties or policy deadlines. A demand for documents is a request unless a specific entitlement is established.

Client-facing engagement confirmation (a different document that shares the name):

- [ ] `[VA]` RPC 1.2, 1.4, and 1.5: scope, client settlement authority, communications, and fees. Refers to the actual agreement, sent only when representation is established.

## Perspective notes

- **our_draft:** correct claim number, date of loss, and recipient; add the communicate-through-counsel direction and the insurance-information request; remove promises the law does not support.
- **our_served:** a corrected letter, with "verify that the earlier letter did not start a period the user relies on".
- **opponent / neutral:** rare. Treat an insurer's acknowledgment as correspondence (`evidence.md`).
