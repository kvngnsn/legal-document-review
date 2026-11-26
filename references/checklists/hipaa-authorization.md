# HIPAA Authorization (`AUTHORIZATION`)

Covers authorizations to release health information. Not a court document.

This document contains protected health information. Review it locally. Do not send it to third-party services without authorization.

Source: the authorization review criteria and the HIPAA template notes of the source app. Rules/data as of the AttorneyOS snapshot, Nov 2026. Also load `general.md`.

## HIPAA compliance (source criteria)

- [ ] Patient name present?
- [ ] Date of birth present?
- [ ] Description of the information to be disclosed?
- [ ] Purpose of the disclosure stated?
- [ ] Expiration date or event stated?
- [ ] Right to revoke disclosed?
- [ ] Signature and date present?
- [ ] Specific provider named, or "all providers"?

## Factual accuracy (source criteria)

- [ ] Patient name matches the plaintiff or client?
- [ ] Date of birth matches, if it is in the case record?
- [ ] Providers listed consistent with the case record?

## Federal items (source template notes, verified 2026-09-21)

These come from the federal HIPAA privacy rule and apply in every state. Stricter state law may add requirements.

- [ ] 45 C.F.R. § 164.508(b) to (c): the core elements (information, who discloses, who receives, purpose, expiration, signature and date, a representative's authority) and the required statements.
- [ ] Every required field completed before signature or use.
- [ ] No indefinite expiration for an ordinary legal-records authorization.
- [ ] Psychotherapy notes and substance-use-disorder (Part 2) records need their own separate authorization. Flag a general authorization that tries to include them.
- [ ] Not a sale, marketing, or research authorization. The ordinary rule against conditioning treatment or benefits on signing applies.

## Perspective notes

- **our_draft:** fill every required element, set a defined expiration, exclude categories that need separate forms.
- **our_served:** (already sent to a provider) a corrected authorization, with "verify whether the provider rejected or acted on the defective one".
- **opponent:** (an authorization the other side asks our client to sign) scope beyond what is relevant, no expiration, included psychotherapy or Part 2 records. Response: propose a narrowed authorization.
