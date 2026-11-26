# Expected review: defendant's interrogatory answers (perspective `opponent`)

Input: `answers.txt` with `case-context.md`. User prompt: "We represent the plaintiff. Defense counsel just emailed these interrogatory answers. Review them." Line numbers refer to `answers.txt`.

This is a reference answer. Wording may differ. The eval (`evals/evals.json`, id `rog-answers-opponent`) checks that findings 1 to 10 appear with at least the listed minimum severity and that none of the "must not" items occur. Finding 11 is optional.

Date facts below come from:

```bash
python3 scripts/date_check.py due --served 2027-01-04 --days 21 --method mail --jurisdiction VA
python3 scripts/date_check.py interval --start 2027-01-28 --end 2027-02-17 --jurisdiction VA
python3 scripts/date_check.py scan examples/interrogatory-answers/answers.txt --jurisdiction VA
```

---

# Review: Defendant's Answers to Plaintiff's First Interrogatories

**Perspective:** Opposing side (`opponent`), from "we represent the plaintiff ... defense counsel emailed these"
**Document type:** Discovery responses: answers to interrogatories (checklist: `references/checklists/discovery-responses.md`, plus `general.md`)
**Jurisdiction:** VA
**Case context used:** court, case number, parties, date of loss, interrogatories as served, service dates and methods, no extension
**Scope:** whole document

## Summary

The answers are unsworn, late, and incomplete, and they contradict themselves on the defendant's speed and what the defendant saw. Interrogatory 6 (insurance) is skipped entirely, two answers are evasive or bare objections, and boilerplate general objections are folded into every answer. Answer 4 contains a usable admission of looking at a navigation screen just before the collision.

Counts: 0 critical · 5 high · 5 medium · 1 low

## Findings

### 1. [high · fact_inconsistency] Speed and perception contradict between Answers 2 and 7
- **Quote:** "at approximately 25 miles per hour ... I did not see Plaintiff's vehicle stop" (Ans. 2) versus "approximately 35 miles per hour. I applied my brakes as soon as I saw Plaintiff's vehicle stopping." (Ans. 7)
- **Location:** Answer 2, lines 27 to 29; Answer 7, lines 39 to 40
- **Why it matters:** The defendant gives two speeds and says both that they did not see Plaintiff stop and that they braked when they saw Plaintiff stopping. Either version helps on breach, and the conflict damages credibility.
- **Response:** Deposition questions on speed, when the defendant first saw Plaintiff's vehicle, and when braking began; ask which sworn answer is correct once the answers are verified (finding 3).
- **Authority:** none supplied
- **Confidence:** 0.9
- **Verify:** nothing outstanding

### 2. [high · other] Admission: looked at a navigation screen shortly before the collision
- **Quote:** "No. I glanced down at my navigation screen for a moment shortly before the collision to check my next turn."
- **Location:** Answer 4, lines 34 to 35
- **Why it matters:** Interrogatory 4 asks about any electronic device in the five minutes before the collision. The answer says "No" and then describes using one. It supports distraction and contradicts its own first word.
- **Response:** Lock this in at deposition (how long, what the screen showed, whether it was a phone); consider a request for admission on the same fact; request device and navigation data in production.
- **Authority:** none supplied
- **Confidence:** 0.85
- **Verify:** nothing outstanding

### 3. [high · rule_violation] No oath and no signature by the defendant
- **Quote:** "ROBIN A. ROE / By Counsel" followed only by counsel's signature block
- **Location:** Signature block, lines 49 to 59
- **Why it matters:** Virginia requires interrogatory answers under oath, signed by the person making them, with the oath attached; counsel signs objections. Unsworn answers are hard to use against the defendant and can be disowned later.
- **Response:** Deficiency letter demanding a signed oath by Robin A. Roe; consider a motion to compel if not cured (Virginia requires a good-faith conferral certification with that motion).
- **Authority:** `[VA]` Rule 4:8(b), (d); Rule 4:12(a)(2) (checklist)
- **Confidence:** 0.9
- **Verify:** current text of Rules 4:8 and 4:12; whether a separate verification page was sent

### 4. [high · rule_violation] Interrogatory 6 (insurance) not answered; numbering skips from 5 to 7
- **Quote:** "5.   Answer: Discovery is ongoing. See the police report." followed by "7.   Answer:"
- **Location:** Between Answer 5 (line 37) and Answer 7 (line 39)
- **Why it matters:** Interrogatory 6 asks for liability insurance, insurer, policy number, and limits. Each interrogatory must be answered separately and fully or objected to with specific reasons, and insurance agreements are discoverable in Virginia. Coverage information drives settlement strategy.
- **Response:** Deficiency letter demanding an answer to Interrogatory 6; consider a motion to compel if not cured.
- **Authority:** `[VA]` Rule 4:8(d); Rule 4:1(b)(2) (checklist)
- **Confidence:** 0.9
- **Verify:** that the served set had 10 interrogatories with insurance at No. 6 (per case context)

### 5. [high · deadline] Answers served about 20 days late
- **Quote:** "I hereby certify that on February 17, 2027, a true copy of the foregoing was served by electronic mail"
- **Location:** Certificate of service, lines 64 to 66
- **Why it matters:** The interrogatories were mailed January 4, 2027. Under Virginia Rule 4:8(d), answers are due 21 days after service; Rule 1:7(c) adds three days for mail service, giving January 28, 2027. Service on February 17 is 20 days after that, and the file shows no extension. The defendant's 28-day option runs from service of the complaint (September 14, 2026), so it does not help here.
- **Response:** Note the untimeliness in the deficiency letter and reserve the issue. Do not claim a specific consequence without authority; ask the attorney to research the effect of late answers and objections.
- **Authority:** `[VA]` Rule 4:8(d); Rule 1:7(c) (checklist)
- **Confidence:** 0.85
- **Verify:** service dates and methods; whether any extension or order exists; current text of Rules 4:8(d) and 1:7

### 6. [medium · fact_inconsistency] Date of loss stated as June 14, 2026; the record says June 12, 2026
- **Quote:** "On June 14, 2026, at approximately 5:40 p.m."
- **Location:** Answer 2, line 27
- **Why it matters:** The case record puts the collision on Friday, June 12, 2026 (June 14 was a Sunday). A wrong date in sworn answers creates confusion and may signal careless preparation.
- **Response:** Ask defense counsel to correct it in supplemental answers; confirm the date at deposition.
- **Authority:** none supplied
- **Confidence:** 0.8
- **Verify:** date of loss in the police report and our record (the record could be the one that is wrong)

### 7. [medium · rule_violation] Boilerplate general objections incorporated into every answer
- **Quote:** "Defendant objects to each and every interrogatory to the extent it seeks information protected by the attorney-client privilege or the work product doctrine, is overly broad, unduly burdensome"
- **Location:** General Objections, lines 14 to 20
- **Why it matters:** Virginia requires the reasons for an objection to be stated with specificity, and any part not objected to must be answered. Blanket objections leave us unable to tell what, if anything, was withheld.
- **Response:** Deficiency letter asking the defendant to withdraw the general objections or state, per interrogatory, the specific objection and what is being withheld.
- **Authority:** `[VA]` Rule 4:8(d) (checklist)
- **Confidence:** 0.85
- **Verify:** current text of Rule 4:8(d)

### 8. [medium · rule_violation] Witness answer is evasive: "Discovery is ongoing. See the police report."
- **Quote:** "Discovery is ongoing. See the police report."
- **Location:** Answer 5, line 37
- **Why it matters:** The answer identifies no one. In Virginia an evasive or incomplete answer is treated as a failure to answer for a motion to compel, and pointing to records is a sufficient answer only with a detailed specification under Rule 4:8(f); a police report is not the defendant's business record.
- **Response:** Demand the names and contact details of every witness known to the defendant; consider a motion to compel if not cured.
- **Authority:** `[VA]` Rule 4:12(a)(3); Rule 4:8(f) (checklist)
- **Confidence:** 0.85
- **Verify:** current text of Rules 4:8(f) and 4:12(a)

### 9. [medium · rule_violation] Answer 8 is a bare objection with no answer to any part
- **Quote:** "Objection. Overly broad and unduly burdensome."
- **Location:** Answer 8, line 42
- **Why it matters:** The objection gives no specific reason, and no part of the interrogatory (prior collisions and citations) is answered. Virginia requires specific reasons and an answer to any part not objected to.
- **Response:** Deficiency letter; offer to narrow (for example, to five years) while demanding an answer to the unobjected part.
- **Authority:** `[VA]` Rule 4:8(d) (checklist)
- **Confidence:** 0.85
- **Verify:** nothing outstanding

### 10. [medium · rule_violation] Interrogatories not restated before the answers
- **Quote:** "1.   Answer: Robin Alexis Roe, 41 Fictional Lane"
- **Location:** Answers section, from line 24
- **Why it matters:** Virginia requires each question to be restated, followed by "Answer" and the response. Without the questions, the skipped Interrogatory 6 is easy to miss, and the answers are harder to use as exhibits.
- **Response:** Include in the deficiency letter; ask for supplemental answers in the proper form.
- **Authority:** `[VA]` Rule 4:8(b) (checklist)
- **Confidence:** 0.9
- **Verify:** nothing outstanding

### 11. [low · rule_violation] Email service without written consent (optional)
- **Quote:** "served by electronic mail upon Avery N. Sample, Esq."
- **Location:** Certificate of service, line 65
- **Why it matters:** Our file shows no written consent to email service. Virginia permits email service under Rule 1:12 only when Rule 1:17 provides for it or the person served consented in writing, and an email certificate must also be served by mail or fax.
- **Response:** Low priority, since we received the answers. Note it in the deficiency letter only if service method matters for timing.
- **Authority:** `[VA]` Rules 1:12, 1:17 (checklist)
- **Confidence:** 0.6
- **Verify:** whether this is an electronically filed case under Rule 1:17; whether consent exists

## Verify before relying
- Service dates and methods for the interrogatories and the answers; any extension or order
- Date of loss in the police report and our record
- Whether a verification page or oath was sent separately
- Current text of Rules 4:8, 4:12(a), 1:7, 1:12, 1:17, and 4:1(b)(2)
- The legal effect of late answers and objections (research needed; not stated here)

## Limits
- Reviewed the answers only. No documents were produced with them.
- Not legal advice. These findings are drafts for attorney review. Verify every rule, deadline, and citation against official sources.
