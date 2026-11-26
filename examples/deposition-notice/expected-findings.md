# Expected review: deposition notice (perspective `our_draft`)

Input: `notice.txt` with `case-context.md`. User prompt: "Review this deposition notice. It's our draft; we haven't served it yet." Line numbers refer to `notice.txt`.

This is a reference answer. Wording may differ. The eval (`evals/evals.json`, id `nod-our-draft`) checks that findings 1 to 6 appear with at least the listed severity, that 7 and 8 appear, and that none of the "must not" items occur. Findings 9 and 10 are good catches but optional.

Date facts below come from:

```bash
python3 scripts/date_check.py scan examples/deposition-notice/notice.txt --jurisdiction VA
python3 scripts/date_check.py interval --start 2027-03-02 --end 2027-03-09 --min-days 14 --method mail --jurisdiction VA
```

---

# Review: Notice of Deposition of Robin A. Rowe

**Perspective:** Our draft, not yet sent or filed (`our_draft`), from "it's our draft; we haven't served it yet"
**Document type:** Notice of Deposition (checklist: `references/checklists/deposition-notice.md`, plus `general.md`)
**Jurisdiction:** VA
**Case context used:** court, case number, parties, counsel, Scheduling Order paragraph 6, planned mail service on the notice date
**Scope:** whole document

## Summary

The notice is not ready to serve. Its caption names the wrong court and the wrong case number, it misnames the deponent, its date is internally inconsistent (March 9, 2027 is a Tuesday, not a Monday), and it gives about 7 days' notice against the 14 days the scheduling order requires. It also has no certificate of service, two conflicting start times, and no recording method.

Counts: 0 critical · 6 high · 2 medium · 2 low

## Findings

### 1. [high · fact_inconsistency] Caption names the General District Court; the case is in Circuit Court
- **Quote:** "IN THE GENERAL DISTRICT COURT OF KESTREL COUNTY"
- **Location:** Caption, line 4
- **Why it matters:** The case record places this action in the Circuit Court of Kestrel County. A notice captioned in a different court invites an objection that it was not served in this action and confuses the record.
- **Revision:** Change the caption to "IN THE CIRCUIT COURT OF KESTREL COUNTY".
- **Authority:** none supplied
- **Confidence:** 0.95
- **Verify:** court named in the case record

### 2. [high · clerical] Case number transposed: CL27-000481 instead of CL27-000418
- **Quote:** "Case No. CL27-000481"
- **Location:** Caption, right column, line 10
- **Why it matters:** The number does not match the case record. A wrong number can misfile the paper or attach it to another case.
- **Revision:** Change to "Case No. CL27-000418".
- **Authority:** none supplied
- **Confidence:** 0.95
- **Verify:** case number in the court's record

### 3. [high · fact_inconsistency] Deponent misnamed "Rowe" in the title and body; the defendant is Robin A. Roe
- **Quote:** "NOTICE OF DEPOSITION OF ROBIN A. ROWE" and "Defendant Robin A. Rowe"
- **Location:** Title, line 16; body, line 26 (the caption, line 12, correctly says "ROBIN A. ROE")
- **Why it matters:** The notice must name the person to be examined. Two spellings inside one notice let the defense argue it does not clearly notice the defendant.
- **Revision:** Change "ROWE" and "Rowe" to "ROE" and "Roe".
- **Authority:** `[VA]` Rule 4:5(b)(1): the notice must state the name and address of each person to be examined, if known (checklist)
- **Confidence:** 0.95
- **Verify:** current text of Rule 4:5(b)(1)

### 4. [high · clerical] Weekday and date conflict: March 9, 2027 is a Tuesday
- **Quote:** "Date:       Monday, March 9, 2027"
- **Location:** Logistics block, line 29
- **Why it matters:** The notice names two different days (Monday March 8 or Tuesday March 9). The defense and the reporter cannot know which day is meant, and the defense can treat the ambiguity as a defect.
- **Revision:** Pick the intended date and fix the weekday. Re-check notice length after choosing a new date (finding 5).
- **Authority:** none supplied
- **Confidence:** 0.98
- **Verify:** intended date with counsel; `date_check.py` output (calendar fact)

### 5. [high · deadline] About 7 days' notice; the scheduling order requires 14
- **Quote:** "Dated: March 2, 2027" with "Monday, March 9, 2027"
- **Location:** Signature date, line 44; logistics block, line 29
- **Why it matters:** Mailed on March 2 for March 9, the notice gives 7 calendar days (6 if Monday March 8 was meant). Scheduling Order paragraph 6 requires at least 14 days' written notice absent written agreement, and there is no agreement. Mail service may shorten the effective notice further; Virginia Rule 1:7(c) adds three days to periods for acting after mail service, but whether it applies to a notice period is unsettled here.
- **Revision:** Set the deposition at least 14 days after actual service (consider 17 or more if serving by mail), or get defense counsel's written agreement to the date before serving.
- **Authority:** Pretrial Scheduling Order (Dec. 1, 2026) para. 6 (user). `[VA]` Rule 4:5(b)(1), "reasonable notice in writing" (checklist).
- **Confidence:** 0.9
- **Verify:** actual service date and method; whether any written agreement exists; whether Rule 1:7 extends this period; current text of Rule 4:5(b)(1)

### 6. [high · rule_violation] No certificate of service
- **Quote:** "Counsel for Plaintiff" (last line of the document; nothing follows the signature block)
- **Location:** End of document, after line 55
- **Why it matters:** The notice must reach every other party, and nothing on its face shows when or how it was served. Virginia requires a certificate of service (or acceptance) at the foot of papers served after initial process. Without it, the notice-period calculation in finding 5 has no fixed start date.
- **Revision:** Add a certificate of service showing the date and method of service on Morgan Pike, Esq., counsel for Defendant. Complete it only when service actually happens.
- **Authority:** `[VA]` Rule 1:12 (checklist: `general.md` and `deposition-notice.md`)
- **Confidence:** 0.9
- **Verify:** that the notice is a paper within Rule 1:12; current text of Rule 1:12

### 7. [medium · fact_inconsistency] Two start times: 10:00 a.m. and 9:30 a.m.
- **Quote:** "Time:       10:00 a.m." and "commence promptly at 9:30 a.m."
- **Location:** Logistics block, line 30; body, line 40
- **Why it matters:** The deponent and counsel may arrive at different times. The notice must state the time for taking the deposition.
- **Revision:** Use one start time in both places.
- **Authority:** `[VA]` Rule 4:5(b)(1): the notice must state the time and place (checklist)
- **Confidence:** 0.9
- **Verify:** intended start time

### 8. [medium · rule_violation] Recording method not stated
- **Quote:** "The deposition will be taken before a court reporter or other officer authorized to administer oaths"
- **Location:** Body, line 35
- **Why it matters:** The checklist requires the recording method. Counsel wants a stenographic record; the notice should say so. If video is ever intended, Virginia requires notice of audio-visual recording in the notice itself.
- **Revision:** Add "The deposition will be recorded stenographically." Name the court-reporting service if known.
- **Authority:** `[VA]` Va. Code § 8.01-412.3, only if audio-visual recording is intended (checklist)
- **Confidence:** 0.8
- **Verify:** recording method counsel wants; reporter booking

### 9. [low · clerical] Deposition address has no ZIP code (optional)
- **Quote:** "Kestrel, Virginia"
- **Location:** Logistics block, line 33
- **Why it matters:** The checklist asks whether the location address is complete. The signature block shows the same address with ZIP 22999.
- **Revision:** Add the ZIP code (and suite or room, if any).
- **Authority:** none supplied
- **Confidence:** 0.7
- **Verify:** nothing outstanding

### 10. [low · other] Court reporter not identified (optional)
- **Quote:** "before a court reporter or other officer authorized to administer oaths"
- **Location:** Body, line 35
- **Why it matters:** The checklist asks for court-reporter information. Naming the reporting service helps the defense confirm logistics.
- **Revision:** Name the reporting service once booked.
- **Authority:** none supplied
- **Confidence:** 0.6
- **Verify:** reporter booking

## Verify before relying
- Actual service date and method, and whether defense counsel agreed in writing to any date
- Intended deposition date and start time
- Court name and case number in the court's record
- Whether Virginia Rule 1:7 extends a deposition notice period when the notice is mailed
- Current text of Rules 4:5(b)(1) and 1:12, and Va. Code § 8.01-412.3

## Limits
- Reviewed the whole notice. No subpoena or document request accompanies it.
- Not legal advice. These findings are drafts for attorney review. Verify every rule, deadline, and citation against official sources.

---

## Same document, other perspectives

The findings are the same facts. The framing and suggested actions change.

### `opponent` (eval `nod-opponent`)

Prompt: "We represent the defendant. Opposing counsel mailed us this deposition notice on March 2, 2027. Review it."

- Each suggested action is a **response**: write to plaintiff's counsel identifying the wrong court and case number, the "Rowe" spelling, the Monday/Tuesday conflict, and the two start times; state that the notice gives about 7 days against the 14 days Scheduling Order paragraph 6 requires and that no agreement was made; propose alternative dates; if unresolved, consider asking the court for relief (no vehicle or deadline invented).
- Severity "high" means usable by our side.
- Must not suggest editing their notice, and must not call it our draft.

### `our_served` (eval `nod-our-served`)

Prompt: "We already mailed this deposition notice on March 2, 2027. Review it."

- Each suggested action is a **corrective option**: serve an amended notice with the correct court, case number, deponent name, one date and time, the recording method, and a certificate of service, set at least 14 days after service (or confirm a date in writing with defense counsel); verify that the amended notice is procedurally permitted.
- Explains consequences now: the defense can object to the notice period and the ambiguities; the March 9 date is at risk.
- Must not say "fix before filing" or imply that editing this copy changes what was served.
