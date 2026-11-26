# Evidence and reference material

Covers material that is not a pleading or a party's litigation paper: medical records, bills and invoices, deposition transcripts and other testimony, contracts and agreements shared as evidence, correspondence, police reports, spreadsheets, and photos. Usually reviewed from the `neutral` perspective. Testimony from the other side may be reviewed from `opponent`.

Source: the document-class focus paragraphs of the source review prompt. The source had no other checklist for these. Rules/data as of the AttorneyOS snapshot, Nov 2026.

**Never grade evidence as a pleading.** Do not flag a missing caption, certificate of service, signature block, or court formatting on a bill, a record, or a letter.

**Medical material holds protected health information.** Review it locally. Do not send it to third-party services without authorization.

## Medical records (source focus)

> Check chronology, patient/provider identity, missing pages, inconsistent dates, reported symptoms and treatment, and contradictions. Do not diagnose or infer causation absent source support.

- [ ] Patient identity consistent (name, date of birth, account or record number) on every page?
- [ ] Provider identity consistent?
- [ ] Chronology: dates in order; any visit before the date of loss; gaps in treatment?
- [ ] Missing pages (page "3 of 7" with page 4 absent; cut-off notes)?
- [ ] Reported symptoms and treatment consistent across visits?
- [ ] Contradictions with other records, the intake, or the demand letter?
- [ ] No diagnosis and no causation conclusion unless the record itself states it.

## Bills and invoices (source focus)

> Check amounts, arithmetic, duplicate charges, service dates, payee, payment status, missing support and consistency. Do not invent payments or call a charge fraudulent without evidence.

- [ ] Line items add up to the stated total? Recompute it.
- [ ] Possible duplicate charges (same service, same date, same amount)? Call them "possible duplicates" and ask the provider; never "fraud".
- [ ] Service dates consistent with the medical records and the date of loss?
- [ ] Payee, payer, adjustments, and payment status clear?
- [ ] Supporting records exist for each charge?

## Testimony: deposition transcripts, statements, recorded interviews (source focus)

> Identify contradictions, qualifications, admissions, missing context and follow-up questions with page/line references when present.

- [ ] Cite page and line for every quote when the transcript has them.
- [ ] Contradictions within the testimony and against other evidence.
- [ ] Qualifications ("I think", "approximately", "I don't recall") that weaken a point.
- [ ] Admissions, and follow-up questions for the next deposition or trial.
- [ ] Missing context: exhibits referenced but not attached, off-the-record breaks.

## Agreements, contracts, releases shared as evidence (source focus)

> Check parties, obligations, consideration, scope of release, dates, signatures, ambiguous terms and missing provisions in context.

## Correspondence, spreadsheets, photos, other material (source focus)

> Identify the actual document type from its content, then review the accuracy, completeness, consistency, purpose and any applicable requirements of that type. Correspondence, spreadsheets, photos and other evidence should not be graded as pleadings. For images, limit findings to available extracted text.

## Neutral output rule (source)

> Separate observations from inferences.

Start each "why it matters" with **Observation:** or **Inference:**. Keep inferences cautious and say what would confirm them.
