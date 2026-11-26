# General checklist (every document type)

Load this with every type checklist. For types without their own checklist (summons, cover sheet, lien notice, appeal, post-judgment, other legal documents), this is the checklist.

Source: the default review criteria, the generated-draft check, and the shared Virginia template notes of the source app. Rules/data as of the AttorneyOS snapshot, Nov 2026. Items labeled `[VA]` apply only to Virginia matters. Verify every cited rule against its current official text.

## General compliance (source default criteria)

- [ ] Document is properly formatted for its type?
- [ ] All required parties identified?
- [ ] Date present?
- [ ] Signature block present?
- [ ] No markdown formatting (`**bold**`, `*italic*`, `---`) left in the text? (A sign of an unedited generated draft.)
- [ ] No placeholder text remaining (`[FIELD REQUIRED]` and similar) that should be filled?
- [ ] Professional legal formatting throughout?

## Factual accuracy (source default criteria)

Compare against the case context the user supplied. With no case context, check internal consistency only and say so in the limits.

- [ ] All party names match the case record?
- [ ] All dates match the case record?
- [ ] All locations match the case record?
- [ ] Attorney information matches (name, bar number, address, phone, email)?
- [ ] Firm information matches?
- [ ] No facts that contradict the case record?
- [ ] No information that is not supported by the case record? (The source called this "hallucinated information". It matters most for AI-generated drafts.)

## Internal consistency (apply to every document)

The source's fact-inconsistency category covers contradictions inside the document as well as against the record. Check each of these everywhere it appears: caption, title, body, signature block, certificate, exhibits.

- [ ] Party names spelled the same way everywhere?
- [ ] Case number the same everywhere?
- [ ] Court name the same everywhere?
- [ ] Each date the same everywhere, and its stated weekday correct? Run `scripts/date_check.py scan`.
- [ ] Times, amounts, and counts consistent?
- [ ] Numbered paragraphs or requests sequential, with no gaps or repeats?

## Generated-draft critical errors `[VA]` (source generated-draft check)

The source ran this check on freshly generated Virginia drafts. It reported only errors "that would block filing". Use it from the `our_draft` perspective, and from `our_served` to explain exposure.

1. Placeholder text remaining, like `[DATE]`, `[AMOUNT]`, `[NAME]`, `[TO BE DETERMINED]`.
2. Bracketed optional text `[LIKE THIS]` still present.
3. Missing VSB number in the signature block.
4. Missing specific dollar amount in the ad damnum (complaint and demand documents only). See `complaint.md` for the rule cite.
5. Party names that do not match the case record.
6. Wrong court name.
7. Certificate of service missing entirely. The source called it "required on all VA filings". Rule 1:12 requires a certificate or acceptance of service at the foot of pleadings and other papers served after the initial process; verify that the document is within that rule.
8. Missing "COMES NOW" opening in complaints. The source treated this as critical, but it cites no rule for it. Report it as `low` house style unless the user says the firm or court requires it.

## Virginia court requirements `[VA]` (source template notes, verified 2026-09-21)

- [ ] `[VA]` Rules 1:4 and 1:5: essential facts, numbered paragraphs where applicable, signature and counsel details. Va. Code § 8.01-271.1 also governs counsel signatures.
- [ ] `[VA]` Rule 1:16(a)(1): US Letter paper and double-spaced typed material for filings, except quotations, subject to the electronic-filing provisions. Served discovery that is not filed is outside that filing rule; double spacing there is house style.
- [ ] `[VA]` Rules 1:12 and 1:17: service by an authorized method, with the date and method certified where required. Email service counts only when Rule 1:17 provides for it or the person served consented in writing. When service is by email, Rule 1:12 also requires a certificate of email service to be served by mail or fax on or before the day of service.
- [ ] `[VA]` Rules 1:15 and 4:15: local procedures and motion setting and notice. A generic document does not supply local clearance.
- [ ] `[VA]` Rule 1:7: service-method days. When a party must act within a prescribed number of days after service on counsel, no days are added for hand delivery, fax, or email completed by 5:00 p.m.; one day for next-day commercial delivery or same-day methods completed after 5:00 p.m.; three days for mail. `scripts/date_check.py` models this table.

## Content controls (source template notes)

Flag a document, or a draft, that does any of these:

- States service, a signature, notarization, conferral, consent, an exhibit, a production, an injury, damages, or a legal deadline that the record does not support.
- Uses request numbering or request text in a response that does not match the actual served requests.
- Hides unknowns instead of leaving them visible for counsel.

## Court formatting belongs only on court documents

Do not apply caption, certificate-of-service, or filing-format checks to letters, agreements, bills, medical records, or other evidence (source rule: "Only apply court formatting/service rules to documents where they belong").
