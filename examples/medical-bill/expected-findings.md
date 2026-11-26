# Expected review: provider statement (perspective `neutral`)

Input: `statement.txt` with `case-context.md`. User prompt: "Check this urgent care bill before we add it to the specials. It's evidence, not a pleading." Line numbers refer to `statement.txt`.

This is a reference answer. Wording may differ. The eval (`evals/evals.json`, id `bill-neutral`) checks that findings 1 to 4 appear with at least the listed minimum severity, that observations are kept apart from inferences, and that none of the "must not" items occur. Finding 5 is optional.

The date scan flags four Saturday service dates. That is a calendar fact, not a finding: urgent care clinics see patients on weekends.

---

# Review: Kestrel Valley Urgent Care itemized patient statement

**Perspective:** Other evidence or reference material (`neutral`), from "it's evidence, not a pleading"
**Document type:** Bill / invoice (checklist: `references/checklists/evidence.md`)
**Jurisdiction:** VA (not relevant to these checks)
**Case context used:** date of loss, intake treatment summary
**Scope:** whole statement

## Summary

The statement's total does not match its line items, it may double-bill one X-ray, and it shows a visit two days before the collision that conflicts with the intake account of when treatment began. Confirm all three with the provider before the bill goes into medical specials.

Counts: 0 critical · 2 high · 2 medium · 1 low

## Findings

### 1. [high · fact_inconsistency] Visit dated two days before the collision, billed as "established patient"
- **Quote:** "06/10/2026 SVC-201   Urgent care visit, established patient          $185.00"
- **Location:** Line item 1, line 16
- **Why it matters:** **Observation:** the date of loss is June 12, 2026, and the intake says Dana Doe first sought care the day after the collision; this line shows a June 10 visit. **Inference:** either the date is a billing error or there was earlier care, which the defense would treat as a possible prior condition. The bill alone does not show which.
- **Follow-up:** Ask the provider whether a June 10 visit occurred and request its record; ask the client. Leave the line out of specials until resolved.
- **Authority:** none supplied
- **Confidence:** 0.85
- **Verify:** the provider's visit record for June 10, 2026; the client's account

### 2. [high · other] Line items add to $895.00; stated total and balance are $835.00
- **Quote:** "Total charges:               $835.00"
- **Location:** Totals, line 22 (balance due, line 24)
- **Why it matters:** **Observation:** $185 + $240 + $160 + $160 + $150 = $895, which is $60 more than the stated total. **Inference:** a line item or the total is wrong. Using either figure in a demand invites a challenge to the specials.
- **Follow-up:** Request a corrected itemized statement and use only the corrected figure.
- **Authority:** none supplied
- **Confidence:** 0.95
- **Verify:** corrected statement from the provider

### 3. [medium · other] Possible duplicate X-ray charge on June 13
- **Quote:** "06/13/2026 SVC-415   X-ray, cervical spine, 3 views                  $160.00" (appears twice)
- **Location:** Line items 3 and 4, lines 18 to 19
- **Why it matters:** **Observation:** the same code, description, date, and amount appear on two lines. **Inference:** it may be a duplicate entry, or two separate studies were done; the statement does not say. The $60 total discrepancy in finding 2 is not explained by this line.
- **Follow-up:** Ask the provider whether two studies were performed and request the imaging records.
- **Authority:** none supplied
- **Confidence:** 0.7
- **Verify:** imaging records for June 13, 2026

### 4. [medium · fact_inconsistency] "Established patient" on June 10 but "new patient" on June 13
- **Quote:** "Urgent care visit, established patient" (June 10) and "Urgent care visit, new patient" (June 13)
- **Location:** Line items 1 and 2, lines 16 to 17
- **Why it matters:** **Observation:** a patient seen on June 10 would not be new on June 13. **Inference:** one of the two entries is wrong, which bears on finding 1.
- **Follow-up:** Raise with the provider together with finding 1.
- **Authority:** none supplied
- **Confidence:** 0.75
- **Verify:** provider records

### 5. [low · other] Payment status unclear (optional)
- **Quote:** "Insurance claim status: submitted 07/01/2026." with "Payments and adjustments:      $0.00"
- **Location:** Lines 23 and 26
- **Why it matters:** **Observation:** an insurance claim was submitted a month before the statement date, but no payment or adjustment is shown. **Inference:** the balance may be out of date.
- **Follow-up:** Request an updated ledger showing payments and adjustments before computing specials.
- **Authority:** none supplied
- **Confidence:** 0.6
- **Verify:** updated ledger

## Verify before relying
- Corrected itemized statement and updated ledger from the provider
- Whether a June 10, 2026 visit occurred, and its record
- Imaging records for June 13, 2026

## Limits
- Reviewed the statement only, not the treatment records. No diagnosis or causation conclusion is drawn.
- This statement contains health information. Keep it local; do not send it to third-party services without authorization.
- Not legal advice. These findings are drafts for attorney review. Verify every rule, deadline, and citation against official sources.
