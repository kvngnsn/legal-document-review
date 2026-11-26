# Motion (`MOTION`)

Covers motions and supporting briefs, including summary judgment, motions to compel, motions in limine, and trial briefs, plus notices of motion.

Source: the motion review criteria and the Virginia motion template notes (summary judgment, motion to compel, notice of motion) of the source app. Rules/data as of the AttorneyOS snapshot, Nov 2026. Also load `general.md`.

**Document-class focus (source, court documents):** Check claims/defenses, elements, requested relief, factual/legal support, citations, captions, signatures and applicable court requirements. For orders, identify obligations and ambiguities rather than treating them as drafts.

## Format compliance (source criteria)

- [ ] Caption block correct (court, parties, case number, motion title)?
- [ ] Introduction or notice of motion present?
- [ ] Statement of facts present?
- [ ] Legal standard cited?
- [ ] Argument section present?
- [ ] Conclusion present?
- [ ] Signature block present?
- [ ] Proposed order attached or referenced?
- [ ] No markdown formatting?
- [ ] Proper line spacing? `[CA]` double-spaced. `[VA]` see Rule 1:16(a)(1) in `general.md`.

## Factual accuracy (source criteria)

- [ ] Facts consistent with the case record?
- [ ] Legal citations accurate? (A citation cannot be declared verified from its appearance alone. See `output-format.md`.)
- [ ] Correct parties named?
- [ ] Case number correct?
- [ ] Jurisdiction-appropriate rules cited?

## Virginia motions practice `[VA]` (rule text from the source's rules snapshot, retrieved 2026-10-15)

- [ ] `[VA]` Rule 4:15(a): circuit-court civil motions are scheduled on a designated motions day or through designated clerk or chambers personnel. Use the locality's praecipe where one is required; a generic notice does not reserve a hearing. Rule 1:15(b) covers praecipe systems.
- [ ] `[VA]` Rule 4:15(b): reasonable written notice served on all counsel of record at least seven days before the hearing, absent leave and except as paragraph (c) provides. The notice must carry a certification of good-faith conferral.
- [ ] `[VA]` Rule 4:15(c): if a supporting brief is five pages or fewer, the notice and brief must be filed and served at least 14 days before the hearing, and an opposition brief at least seven days before, absent leave. Briefs over five pages get a court-set schedule. Briefs may not exceed 20 double-spaced pages absent leave. Do not apply a universal seven-day deadline.
- [ ] `[VA]` Rule 4:15(e): for this rule, a pleading is served when actually received by, or in the office of, counsel of record.

## Summary judgment `[VA]` (source template notes, verified 2026-09-21)

- [ ] `[VA]` Rule 3:20: the parties must be at issue, and there must be no genuine dispute of material fact.
- [ ] `[VA]` Va. Code § 8.01-420 restricts using discovery depositions to support summary judgment, with particular exceptions (punitive damages; business entities). Do not import federal Rule 56 affidavit and deposition practice. An ordinary individual PI case is not the all-business-entity exception.
- [ ] `[VA]` An exception concerning punitive damages does not automatically support summary judgment on compensatory liability.

## Motion to compel `[VA]` (source template notes)

- [ ] `[VA]` Rule 4:12(a)(1) to (4): the right court, a permissible motion, a good-faith conferral certification, and expenses that are conditional, not automatic.
- [ ] `[VA]` Rule 4:8(c)(2): copies of the disputed discovery items and certificates made available to the court.
- [ ] `[VA]` Do not assume 21 days have passed, that letters were sent, or that no responses exist. Compute from actual service and extensions. RFA sufficiency runs under Rule 4:11(a).

## Perspective notes

- **opponent:** missing elements of the standard, facts unsupported by the record, mis-cited or suspect authority (flag for verification, do not declare fake without basis), notice or briefing-schedule defects.
- **our_draft:** add missing sections, check every citation against the source, fix notice timing and conferral certification.
- **our_served:** a corrected brief or notice, or rescheduling, with "verify leave requirements".
