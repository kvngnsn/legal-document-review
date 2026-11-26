# Intake Form (`INTAKE_FORM`)

Covers a new-client or prospective-client intake questionnaire or summary. Not a court document.

Source: the intake review criteria and the Virginia intake template notes of the source app. Rules/data as of the AttorneyOS snapshot, Nov 2026. Also load `general.md`.

Intake forms often hold sensitive personal and medical information. Review them locally. Do not send them to third-party services without authorization.

## Completeness check (source criteria)

- [ ] Client full legal name populated?
- [ ] Date of accident populated?
- [ ] Accident location populated?
- [ ] Accident description populated?
- [ ] Defendant name populated (flag if uncertain or conflicting)?
- [ ] Insurance company and claim number populated?
- [ ] Injury description populated?
- [ ] Medical treatment information populated?
- [ ] Emergency room visit documented if mentioned elsewhere in the file?
- [ ] Treating physicians listed?
- [ ] Vehicle information populated?
- [ ] All `[FIELD REQUIRED]` fields noted for attorney follow-up?

## Factual accuracy (source criteria)

- [ ] Client name matches the case record?
- [ ] Accident date matches the case record date of loss?
- [ ] Accident location matches the case record?
- [ ] Defendant name matches the case record (flag any discrepancy)?
- [ ] Insurance information consistent with the case record?
- [ ] Injury description consistent with the medical records?
- [ ] Medical providers listed consistent with the uploaded records?

## Flag specifically (source criteria)

- Conflicting defendant names.
- Pre-existing conditions that need to be documented.
- Gaps in treatment that the defense could use.
- Statements that could hurt the case.

## Virginia items `[VA]` (source template notes, verified 2026-09-21)

- [ ] `[VA]` RPC 1.18 protects qualifying prospective-client information. A disclaimer on the form does not erase duties created by the actual consultation, and the form alone does not conclusively prevent an attorney-client relationship.
- [ ] `[VA]` RPC 1.1, 1.3, 1.4, and 1.6: competent intake, deadline triage, communication, and confidentiality.
- [ ] `[VA]` Flag collection of Social Security numbers, full account numbers, or unnecessary sensitive records through an unsecured questionnaire.
- [ ] `[VA]` Government claims, minors, deceased persons, and prior counsel need separate screening (government notice deadlines can be short; see `government-claim.md`).

## Perspective notes

Intake is internal. Use `our_draft` for a form the firm is preparing, and `neutral` for a completed intake being checked against the file. Treat client statements as evidence: separate what the client said from what the records show.
