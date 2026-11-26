# Complaint (`COMPLAINT`)

Covers original and amended complaints. Source: the complaint review criteria and the Virginia complaint template notes of the source app. Rules/data as of the AttorneyOS snapshot, Nov 2026. Also load `general.md`.

**Document-class focus (source, court documents):** Check claims/defenses, elements, requested relief, factual/legal support, citations, captions, signatures and applicable court requirements. For orders, identify obligations and ambiguities rather than treating them as drafts.

The source's type checklist was written for the California Judicial Council personal-injury form. Those items are labeled `[CA]`. Virginia complaints are pleadings drafted from rules, not a form; use the `[VA]` items for them.

## Court compliance `[CA]` (source criteria, form PLD-PI-001)

Apply only to a California complaint on Judicial Council form PLD-PI-001. Not re-verified in the source.

- [ ] `[CA]` Correct Judicial Council form used (PLD-PI-001)?
- [ ] `[CA]` Attorney info complete (name, State Bar number, firm, address, phone, email)?
- [ ] `[CA]` Court info complete (county, address, branch name)?
- [ ] `[CA]` Plaintiff(s) correctly named?
- [ ] `[CA]` Defendant(s) correctly named?
- [ ] `[CA]` Does 1-100 included?
- [ ] `[CA]` Case type checkboxes correct (motor vehicle, personal injury, and so on)?
- [ ] `[CA]` Jurisdiction checkbox correct (unlimited civil for PI)?
- [ ] `[CA]` Amount "according to proof" checked (never a specific dollar amount)?
- [ ] `[CA]` Correct causes of action checked (motor vehicle, general negligence, and so on)?
- [ ] `[CA]` All applicable damages checked in section 11?
- [ ] `[CA]` Section 9 claims statute checked only if there is a government defendant?
- [ ] `[CA]` Section 3 plaintiff exceptions checked only if the plaintiff is a minor or a corporation?
- [ ] `[CA]` Section 5 defendant exceptions checked only if a defendant is not a natural person?
- [ ] `[CA]` Section 13 relief within jurisdiction checked?
- [ ] `[CA]` Compensatory damages checked?
- [ ] `[CA]` Date and attorney signature block complete?

## Virginia requirements `[VA]` (source template notes, verified 2026-09-21)

- [ ] `[VA]` Titled **COMPLAINT** as the initial pleading. Rule 3:2(a).
- [ ] `[VA]` Caption names the court and all parties. The rule does not prescribe boxes, parentheses, or alignment. Rule 3:2(b).
- [ ] `[VA]` Concise essential facts in numbered paragraphs. Rule 1:4(d), (j).
- [ ] `[VA]` Monetary claim states a specific dollar amount demanded. Rule 3:2(c)(ii). (The opposite of the `[CA]` "according to proof" item.)
- [ ] `[VA]` Letter paper, double-spaced typed material, except quotations, subject to the electronic-filing provisions. Rule 1:16(a)(1).
- [ ] `[VA]` Signature line, attorney name, VSB number, address, phone, email (fax if any). Rules 1:4(c), (l), 1:5(a); Va. Code § 8.01-271.1.
- [ ] `[VA]` Defendant's last-known address furnished for the clerk. Va. Code § 8.01-290. (It need not sit in the caption.)
- [ ] `[VA]` Negligence: supported facts for duty, breach, causation, and injury. Venue facts. Va. Code § 8.01-262 governs venue. A general negligence allegation need not list every particular. Rule 3:18(b).
- [ ] `[VA]` Jury demand, if included, is an election. Rule 3:21.
- [ ] `[VA]` No attorney-fee request without an identified legal basis. Rule 3:25(b).
- [ ] `[VA]` No generic notary block or claim that initial service already occurred. Verification depends on the governing statute. Rule 1:12 addresses papers after initial process, not the complaint's own service. Rules 1:10, 1:12.
- [ ] `[VA]` Selected court's local and electronic-filing directions checked. Rules 1:15 to 1:17.
- [ ] `[VA]` Generated-draft checks in `general.md`, including the source's "COMES NOW" item (house style, no rule cited).

## Factual accuracy (source criteria)

- [ ] Plaintiff name matches the case record?
- [ ] Defendant name matches the case record (check for name discrepancies)?
- [ ] Date of loss matches the case record?
- [ ] Accident location matches the case record?
- [ ] Court and county match the confirmed courthouse?
- [ ] Attorney name and bar number match (State Bar number in CA; VSB number in VA)?
- [ ] Firm name and address match?
- [ ] Case number matches (or is blank if not yet assigned)?

## Statute of limitations

The source's severity scale treats a missed statute of limitations as `critical`. Compare the filing date (or today, for a draft) with the date of loss only if the user supplies the limitations period or it appears in a checklist. Otherwise put "check limitations period" in `verify`; do not state a period from memory.

## Perspective notes

- **opponent:** missing elements, unsupported allegations, wrong defendant or date, venue facts, relief not supported. Responses: demurrer or other responsive-pleading points to consider, and discovery to pin down allegations. Name a procedural vehicle only with an authority the user supplied or a checklist cite.
- **our_draft:** add missing elements and facts, fix names, dates, court, and damages amount.
- **our_served:** amendment options, with "verify leave requirements and timing".
