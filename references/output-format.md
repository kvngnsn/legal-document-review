# Output format

Every review produces the same structure: a header, a short summary, the findings sorted by severity, a verify list, and the limits. Give Markdown by default. Give JSON (schema below) when the user asks for it or when another tool will read the result.

The finding fields, severities, and categories are ported from the source reviewer (prompt version `review-v2.0`). The `verify` field and the authority rules are added by this skill.

## Severity (source definitions)

| Severity | Meaning |
|---|---|
| `critical` | Fatal to the document: would lose on motion, missed statute of limitations, fake citation. |
| `high` | Likely to be exploited by opposing counsel. From the `opponent` perspective: a weakness our side can likely use. |
| `medium` | Warrants correction or follow-up appropriate to the review perspective. |
| `low` | Nice-to-have polish. |

Sort findings by severity, then by confidence (highest first). That is the source's sort order.

## Category (source definitions; use exactly one)

| Category | Use for |
|---|---|
| `legal_reasoning` | Flawed argument, missing element, inadequate fact-to-law mapping. |
| `rule_violation` | Court rules: formatting, page limit, caption, signature block, certificate of service, and similar. |
| `fact_inconsistency` | A fact in the document contradicts the case record (date of loss, jurisdiction, names) or another part of the same document. |
| `deadline` | Wrong deadline stated, missed deadline, ambiguous deadline, too-short notice period. |
| `clerical` | Wrong attorney name, typo in case number, mismatched bar number. |
| `citation` | Citation appears fabricated, wrong reporter, wrong page, or does not match the stated holding. |
| `other` | Anything that does not fit, including useful admissions found from the `opponent` perspective. |

## Finding fields

| Field | Rule |
|---|---|
| `severity` | One of the four above. |
| `category` | One of the seven above. |
| `title` | 80 characters or fewer. |
| `quote` | Verbatim excerpt from the document, 300 characters or fewer. Copy it exactly, including typos. For something missing, quote the nearest text and say what is absent ("No certificate of service follows this signature block"). Never paraphrase inside the quote. |
| `location` | Where the quote is: page, paragraph number, line, caption, heading, signature block, certificate, exhibit. Use what the document provides. If it has no page or paragraph numbers, name the section and give a line number from the text you were given. |
| `why_it_matters` | Two or three sentences, written for the chosen perspective. |
| `suggested_action` | One or two sentences. A revision (`our_draft`), a response (`opponent`), a corrective option (`our_served`), or a follow-up (`neutral`). See `perspectives.md`. |
| `authority` | A rule, statute, order, or form, or `null`. Follow the authority rules below. |
| `authority_source` | `user` (the user supplied it), `checklist` (copied from a checklist item that carries the citation), or `null`. |
| `confidence` | 0.0 to 1.0. How sure you are that the issue is real, given the text you have. |
| `verify` | List of what a person must check before relying on the finding. Empty list only when nothing is uncertain. |

## Authority rules

1. Fill `authority` only when the user supplied it (an order, a local rule, a statute they quoted) or when the checklist item you are applying carries the citation.
2. Copy checklist citations exactly as written, including the jurisdiction label. Add "verify current text" to `verify`. The checklist citations come from a rules snapshot and template notes dated 2026, and rules change.
3. Never add a citation from memory. That includes case names, statutes, and rule subsections that do not appear in the checklist or in the user's materials. If a rule probably governs but none was supplied, set `authority` to `null` and put "identify the governing rule" in `verify`.
4. Apply a jurisdiction-labeled item (`[VA]`, `[CA]`, `[MD]`, `[DC]`) only when the matter is in that jurisdiction. If the jurisdiction is unknown, apply only unlabeled items and say so in the limits.
5. Citations that appear inside the reviewed document cannot be declared verified because they look right. Report a `citation` finding only when something is wrong on the face of the document (no reporter, a holding that contradicts the quoted text, a rule number that does not exist in the checklist's list for that jurisdiction). Otherwise list "verify each cited authority" in the verify list.

## Verify flags

Add an item to `verify` whenever a finding depends on something outside the document text:

- a fact from the case record the user gave you (could be the record that is wrong);
- service date or method, agreement between counsel, extensions, court orders;
- whether a rule applies to this document or period;
- holidays and court closures;
- a calculation from `scripts/date_check.py` (it reports calendar facts only).

## Markdown template

```markdown
# Review: <document title as it appears>

**Perspective:** <label> (<key>)<, inferred from "<user words>" if inferred>
**Document type:** <label> (checklist: <file>)
**Jurisdiction:** <VA / CA / MD / DC / unknown>
**Case context used:** <court, case number, parties, key dates, or "none supplied: internal-consistency review only">
**Scope:** <whole document / pages reviewed>

## Summary
<2-4 sentences: the most important problems for this perspective.>
Counts: <n> critical · <n> high · <n> medium · <n> low

## Findings

### 1. [<severity> · <category>] <title>
- **Quote:** "<verbatim>"
- **Location:** <location>
- **Why it matters:** <...>
- **<Revision | Response | Corrective option | Follow-up>:** <...>
- **Authority:** <citation> (<user | checklist>)  or  none supplied
- **Confidence:** <0.0-1.0>
- **Verify:** <items, or "nothing outstanding">

(repeat, sorted by severity then confidence)

## Verify before relying
- <deduplicated list of every verify item, most important first>

## Limits
- <what was not reviewed: images, missing pages, attachments, unknown jurisdiction>
- Not legal advice. These findings are drafts for attorney review. Verify every rule, deadline, and citation against official sources.
```

For `neutral` reviews, start each "Why it matters" with **Observation:** or **Inference:**.

## JSON schema

Return one object. `findings` is an array sorted by severity, then confidence.

```json
{
  "document": "Notice of Deposition of ...",
  "document_type": "NOD",
  "perspective": "our_draft",
  "perspective_inferred_from": "it is our draft",
  "jurisdiction": "VA",
  "case_context_used": ["court", "case number", "parties"],
  "scope": "whole document",
  "summary": "...",
  "counts": {"critical": 0, "high": 0, "medium": 0, "low": 0},
  "findings": [
    {
      "severity": "high",
      "category": "clerical",
      "title": "Case number in caption does not match the case record",
      "quote": "Case No. CL27-000481",
      "location": "Caption, right column",
      "why_it_matters": "...",
      "suggested_action": "...",
      "authority": null,
      "authority_source": null,
      "confidence": 0.9,
      "verify": ["case number in the court's record"]
    }
  ],
  "verify_list": ["..."],
  "limits": ["...", "Not legal advice. Drafts for attorney review. Verify against official sources."]
}
```

If there are no findings, return an empty `findings` array and say so in the summary. Do not invent findings to fill the list.
