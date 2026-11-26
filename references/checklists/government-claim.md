# Government Claim (`GOVT_CLAIM`)

Covers notices of claim against a government entity (state tort-claims notices, local-government notices, FTCA claims, transit-authority claims).

Source: the government-claim review criteria and the Virginia government-claim template notes of the source app. Rules/data as of the AttorneyOS snapshot, Nov 2026. Also load `general.md`.

The source labeled this type "malpractice risk". A missed or misdirected government notice can bar the claim. Treat a deadline or recipient problem as `critical` unless the record shows it is cured, and always add `verify`.

## Critical compliance (source criteria)

- [ ] Correct government entity identified?
- [ ] Claim filed within the statutory deadline? The source listed these periods. None were re-verified in the source except where a citation is shown. Verify each against current law before relying on it:
  - `[CA]` 6 months from the incident.
  - `[MD]` 1 year (local government) / 3 years (state).
  - `[DC]` 6 months (DC Code § 12-309).
  - `[VA]` Varies by entity. For the Virginia Tort Claims Act, see the `[VA]` items below.
- [ ] All required fields completed?
- [ ] Claimant information complete?
- [ ] Description of the incident complete?
- [ ] Injuries described?
- [ ] Damages amount stated?
- [ ] Signature present?

## Factual accuracy (source criteria)

- [ ] Correct government entity named?
- [ ] Date of incident correct?
- [ ] Location correct?
- [ ] Claimant name matches the plaintiff or claimant?
- [ ] Damages consistent with the case record?

## Virginia items `[VA]` (source template notes, verified 2026-09-21)

- [ ] `[VA]` Va. Code § 8.01-195.6: a Virginia Tort Claims Act notice must state the time and place of the injury, its nature, and the agency alleged to be liable, and is ordinarily due within one year. Receipt in the proper office controls filing, so preserve proof of receipt, not just mailing.
- [ ] `[VA]` Va. Code § 8.01-195.3: defines the waiver of immunity, its limits, and exceptions.
- [ ] `[VA]` One actual statutory recipient selected; instructional alternatives removed before sending.
- [ ] `[VA]` This notice route does not cover local-government notice under Va. Code § 15.2-209, a federal FTCA claim, or a separate transportation entity without confirming the governing statute.
- [ ] `[VA]` The Act's filing period, immunity exceptions, and the separate deadline to sue still need review.

## Perspective notes

- **our_draft:** confirm the entity, the statute, the recipient office, and the deadline; fill every required element.
- **our_served:** confirm receipt by the proper office within the period. If a defect exists, list corrective options with "verify whether a corrected notice can still be timely".
- **opponent:** (a government entity's denial or response) note stated grounds and any deadline it triggers; verify.
