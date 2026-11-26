# legal-document-review

A Claude skill that reviews a litigation document from the perspective you choose and returns severity-ranked, quoted findings with a fix or response for each.

## What it does

- Reviews from one of four perspectives, each with its own goal:
  - **Opposing side's document:** attack. Find errors, contradictions, admissions, and objection grounds; suggest responses.
  - **Our draft, not yet sent:** fix. Suggest concrete revisions and missing information.
  - **Our document, already served or filed:** exposure. Explain consequences and corrective options.
  - **Other evidence:** evidentiary use. Reliability, gaps, follow-up, with observations kept apart from inferences.
- Asks for the perspective when it is not clear, instead of guessing.
- Loads a type-specific checklist: complaint, answer, interrogatories, requests for production and admission, discovery responses, deposition notice, subpoena, motion, demand letter, representation letter, preservation letter, settlement and release, retainer, intake form, HIPAA authorization, government claim, and evidence (medical records, bills, transcripts, agreements). A general checklist covers everything else.
- Returns findings with severity, category, an exact quote and location, why it matters, a suggested action, the authority (only when the user supplied it or the checklist carries the citation), a confidence score, and verify flags. Markdown or JSON.
- Includes `scripts/date_check.py`, a stdlib-only checker for weekday/date mismatches, impossible dates, weekends, possible holidays, notice-period day counts, and due dates.

## Quick start

```bash
git clone https://github.com/kvngnsn/legal-document-review ~/.claude/skills/legal-document-review
```

Then ask Claude, for example: "Review this deposition notice. It's our draft; we haven't served it yet." Attach the document and any case context (court, case number, parties, key dates, orders).

The date checker also works on its own:

```bash
python3 scripts/date_check.py scan examples/deposition-notice/notice.txt --jurisdiction VA
python3 scripts/date_check.py interval --start 2027-03-02 --end 2027-03-09 --min-days 14 --method mail --jurisdiction VA
python3 scripts/date_check.py due --served 2027-01-04 --days 21 --method mail --jurisdiction VA
```

## How it works

1. `SKILL.md` is the workflow: gather inputs, fix the perspective, identify the type, run the date checks, review in four passes (checklist, consistency, record, perspective), and write findings.
2. `references/perspectives.md` holds the four perspective instructions. `references/document-types.md` maps document types to checklists and lists the document-class focus, jurisdiction labels, and party labels. `references/output-format.md` defines severities, categories, finding fields, authority rules, and the output templates.
3. `references/checklists/` holds one checklist per document type. Jurisdiction-specific items are labeled `[VA]`, `[CA]`, `[MD]`, or `[DC]`.
4. `examples/` holds three synthetic documents with planted errors and reference reviews. `evals/evals.json` turns them into six evals (all four perspectives plus one where the perspective is unclear), with must-find and must-not lists.

## Limits and "verify" notes

- Rules/data as of the AttorneyOS snapshot, Nov 2026. Virginia rule text comes from the source's copy of the Rules of the Supreme Court of Virginia (retrieved October 15, 2026) and its Virginia template notes (verified September 21, 2026). Rules change. Every cited item is marked "verify current text".
- The checklists are personal-injury oriented and Virginia-first. The California items (from the source's California complaint-form checklist and fee-agreement checks) and the Maryland, DC, and California government-claim deadlines were not re-verified in the source. Treat them as prompts to check.
- The skill never cites from memory. Where no rule was supplied or listed, findings say "none supplied" and flag the rule for verification.
- Virginia's deposition rule (Rule 4:5(b)(1)) requires "reasonable notice" with no fixed number of days. Notice-period findings rely on a user-supplied order or local rule, or are framed as a reasonableness question.
- `date_check.py` reports calendar facts only. Its Virginia holiday additions are ported as-is from the source list, which includes Lee-Jackson Day and omits Election Day; Virginia changed both in 2020. Holiday hits are "verify" prompts, not findings. Check the court's own closing calendar.
- Whether Virginia Rule 1:7's service-method days apply to a given period is reported as a question to verify, not decided.
- Review quality depends on the text available. Scanned images without extracted text, missing pages, and unattached exhibits limit what can be checked.

## Tests

```bash
python3 -m unittest discover -s tests -v
```

Python 3.8 or later, standard library only. Covers the date checker (including holiday and court-day cases ported from the source calendar tests) and consistency checks on the examples, evals, and skill files.

## Provenance

Extracted from AttorneyOS, a Virginia personal-injury litigation app (2025–2026).

## Disclaimer

Not legal advice. Outputs are drafts for attorney review. Verify every rule, deadline, and citation against official sources. All example names, courts, case numbers, addresses, and phone numbers are fictional. Medical records, bills, and HIPAA forms contain protected health information: run reviews locally, and do not send PHI to third-party services without authorization.

## License

MIT. See `LICENSE`.
