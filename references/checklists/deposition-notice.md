# Notice of Deposition (`NOD`)

Covers notices for a party, a non-party witness, an expert, an organization, a records-only deposition, and video or stenographic recording. A deposition **transcript** is testimony: use `evidence.md`. A subpoena that travels with a notice: also use `subpoena.md`.

Source: the NOD review criteria, the pre-generation critical fields, and the Virginia deposition template notes of the source app. Rules/data as of the AttorneyOS snapshot, Nov 2026. Also load `general.md`.

**Document-class focus (source, discovery):** Check scope, numbering, definitions, responsiveness, omissions, inconsistent answers, objections, service information and possible deadlines. Distinguish requests from responses.

## Format compliance (source criteria)

- [ ] Caption block correct (court, parties, case number)?
- [ ] Deponent name and capacity stated (party, non-party witness, expert, organization)?
- [ ] Date, time, and location of the deposition stated?
- [ ] Recording method stated (stenographic, video)?
- [ ] Court reporter information?
- [ ] No markdown formatting?
- [ ] Proper notice period given under the jurisdiction's rules? (Needs a rule or order. See "Notice period" below.)
- [ ] Certificate of service present or noted?

## Factual accuracy (source criteria)

- [ ] Deponent name spelled correctly, and the same in the title, body, and any subpoena?
- [ ] Date and time logistically feasible? Weekday matches the date? Not a weekend or court holiday? Run `scripts/date_check.py scan`.
- [ ] Location address complete and correct?
- [ ] Correct parties named in the caption?

## Critical fields a draft must state (source pre-generation fields)

The source asked counsel for these before drafting any deposition notice. A draft that lacks one has a gap to fill:

- [ ] Full name of the deponent.
- [ ] Date and time of the deposition (or an explicit "TBD" that counsel accepted).
- [ ] Location or address (or the remote platform).

## Notice period

Most notice-period findings need two dates and a rule:

1. **Start:** the date of service. If the notice has no certificate of service, use the date on the notice and add "actual service date" to `verify`.
2. **End:** the deposition date.
3. **Rule:** the minimum period from a scheduling order, local rule, or statute **the user supplied**, or the `[VA]` items below.

Run `python3 scripts/date_check.py interval --start <service> --end <deposition> --min-days <N> --method <method> --jurisdiction <J>`. Report the calendar-day count and shortfall as facts. Report the legal conclusion only with the rule that supports it.

- `[VA]` Rule 4:5(b)(1) requires "reasonable notice in writing to every other party to the action". It sets **no fixed number of days**. Never state that Virginia's deposition rule requires a specific number of days. When the user supplies no order or local rule, frame short notice as a reasonableness question with `verify`.
- `[VA]` Rule 4:5(b)(3): the court may for cause shown enlarge or shorten the time for taking the deposition.
- `[VA]` If the notice was mailed, Rule 1:7(c) adds three days to periods for acting after service by mail. Whether that extends a notice period is a legal question: verify.

## Virginia items `[VA]` (source template notes, verified 2026-09-21; rule text from the source's rules snapshot, retrieved 2026-10-15)

- [ ] `[VA]` Rule 4:5(b)(1): the notice must state the time and place for taking the deposition and the name and address of each person to be examined, if known; if the name is not known, a general description sufficient to identify the person or the class or group. If a subpoena duces tecum will be served on the deponent, the designation of materials must be attached to or included in the notice.
- [ ] `[VA]` Rule 4:5(a): leave of court is needed if the plaintiff seeks a deposition before the defendant's responsive-pleading period under Rule 3:8 expires, with the exceptions stated in the rule (defendant already served a deposition notice, or special notice under 4:5(b)(2)).
- [ ] `[VA]` Rule 4:5(a1)(i): a party's deposition (or an organization's designee) is taken in the county or city where suit is pending, an adjacent county or city, a place the parties agree on, or a place the court designates for good cause.
- [ ] `[VA]` Rule 4:5(a1)(ii): a non-party witness's deposition is taken where the witness resides, is employed, or has a principal place of business; at an agreed place; or where the court designates for good cause.
- [ ] `[VA]` Rule 4:5(b)(7): a deposition by telephone or video conference is taken before an appropriate officer in the locality where the deponent is present.
- [ ] `[VA]` A notice is not a subpoena. It does not compel a non-party. Check witness status, required process, and service (template notes; Rule 4:5(a): "The attendance of witnesses may be compelled by subpoena").
- [ ] `[VA]` Organization deponent: Rule 4:5(b)(6) requires the notice to describe the matters for examination with reasonable particularity, and requires the serving party and the organization to confer in good faith about those matters. A generic "person most knowledgeable" label is not the Virginia procedure.
- [ ] `[VA]` Party deponent with a document request: Rule 4:5(b)(5) applies the Rule 4:9 procedure, including its timing. A short notice does not shorten the document-response time.
- [ ] `[VA]` Expert deponent: Rule 4:1(b)(4)(A)(ii) and (C) cover deposing an identified trial expert and reasonable fees. Confirm expert status and any court deadline.
- [ ] `[VA]` Audio-visual recording: Va. Code § 8.01-412.3 requires notice of audio-visual recording in the notice (and in any attendance subpoena). Do not treat remote attendance, video recording, and stenographic transcription as the same thing. Editing a recording needs a stipulation or order under Rule 4:7A(c).
- [ ] `[VA]` Records-only notice: it accompanies actual Rule 4:9A process and cannot replace an issued subpoena. Health records follow Va. Code § 32.1-127.1:03.
- [ ] `[VA]` Certificate of service: Rule 1:12 (see `general.md`).

## Perspective notes

- **opponent:** defects become responses: a letter raising the wrong caption, the misnamed deponent, the unclear date, or too-short notice; a proposed alternative date; a written objection or a motion to consider if not resolved. Do not invent the procedural vehicle or its deadline.
- **our_draft:** fix before service: correct caption, deponent, date and weekday; set a date that satisfies the supplied order or reasonableness; add the certificate of service and recording method.
- **our_served:** options: serve an amended notice with the corrections and adequate notice; confirm the date with opposing counsel in writing; verify that the amended notice is procedurally permitted and restarts any notice period the user's rules impose.
- **neutral:** rare for a notice. Treat it as a record of what was scheduled.

## Do not

- Do not state a fixed Virginia notice period. Rule 4:5(b)(1) says "reasonable".
- Do not assume the deposition date was agreed unless the user says so.
- Do not treat a notice to a non-party as compelling attendance.
