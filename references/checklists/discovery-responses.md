# Discovery responses (answers to interrogatories, responses to requests for production or admission)

The source had no separate checklist for responses. Its reviewer used the default checklist (`general.md`) plus the discovery focus, which says to "distinguish requests from responses". This file adds the source's Virginia discovery-response, interrogatory, RFP, RFA, and motion-to-compel template notes, and rule text from its rules snapshot. Rules/data as of the AttorneyOS snapshot, Nov 2026.

**Document-class focus (source, discovery):** Check scope, numbering, definitions, responsiveness, omissions, inconsistent answers, objections, service information and possible deadlines. Distinguish requests from responses.

## Checks (default criteria and discovery focus applied to responses)

- [ ] Caption matches the requests (court, parties, case number, set number)?
- [ ] Responding party identified, and the response is to the right set?
- [ ] Every request has a response, in order? Look for skipped numbers.
- [ ] Each answer is responsive to its request, complete, and not evasive?
- [ ] Answers consistent with each other, and with the case record (date of loss, location, parties)?
- [ ] Objections are specific to the request, not general boilerplate incorporated into every answer?
- [ ] Where an objection covers only part of a request, is the rest answered?
- [ ] Signatures: who signed, and in what capacity?
- [ ] Certificate of service present, with date and method?
- [ ] Timeliness: compare the service date of the requests with the service date of the responses. Run `scripts/date_check.py due`.

## Virginia items: answers to interrogatories `[VA]` (rule text from the source's rules snapshot, retrieved 2026-10-15)

- [ ] `[VA]` Rule 4:8(b): the answering party must restate each question, then insert the word "Answer" and state the response. The oath and certificate of service must be attached.
- [ ] `[VA]` Rule 4:8(d): each interrogatory answered separately and fully in writing under oath, except to the extent objected to; reasons for an objection stated with specificity; any part not objected to must be answered. Answers signed by the person making them; objections signed by the attorney making them.
- [ ] `[VA]` Rule 4:8(d): answers due within 21 days after service of the interrogatories, except that a defendant may serve answers or objections within 28 days after service of the complaint on that defendant; the court may allow a shorter or longer time. Rule 1:7 may add days for the service method.
- [ ] `[VA]` Rule 4:8(f): answering by reference to business records is sufficient only if the burden is substantially the same for both sides and the specification is detailed enough for the asking party to locate and identify the records as readily as the answering party could.
- [ ] `[VA]` Rule 4:12(a)(3): an evasive or incomplete answer is treated as a failure to answer for a motion to compel. Rule 4:12(a)(2): a motion to compel must carry a certification of good-faith conferral.
- [ ] `[VA]` Rule 4:1(b)(2): the existence and contents of liability-insurance agreements are discoverable. A skipped or refused insurance interrogatory is a finding.

## Virginia items: responses to requests for production `[VA]`

- [ ] `[VA]` Rule 4:9(b)(ii): written response within 21 days after service of the request (defendant: 28 days after service of the complaint; the court may change the time). For each item or category, state that inspection will be permitted as requested, unless objected to with reasons stated with specificity. If objection is made to part, specify the part and permit production of the rest. An objection must state whether responsive materials are being withheld on the basis of that objection.
- [ ] `[VA]` Rule 4:1(b)(6) (template notes): privilege descriptions for withheld material.

## Virginia items: responses to requests for admission `[VA]`

- [ ] `[VA]` Rule 4:11(a): each matter is admitted unless a written answer or objection, signed by the party or the attorney, is served within 21 days after service of the request (a defendant need not answer before 28 days after service of the complaint, unless the court shortens the time). Late responses are a `critical` or `high` timeliness question: verify.
- [ ] `[VA]` Rule 4:11(a): an answer must specifically deny the matter or state in detail why the party cannot truthfully admit or deny. A denial must fairly meet the substance. Lack of information is not a reason unless the party states it made reasonable inquiry and the information known or readily obtainable is insufficient.
- [ ] `[VA]` Rule 4:11(a): a party may not object solely because the matter presents a genuine issue for trial.

## Content controls (source template notes)

- The oath belongs to interrogatory answers. It is not a universal requirement for RFP or RFA responses.
- Never treat a response module as limited to one request per type. Every actual request needs its own response.
- A response must not invent a denial, privilege, production, inquiry, or notarization.

## Perspective notes

- **opponent:** missing oath or party signature, general objections, unanswered requests, evasive answers, contradictions between answers, admissions. Responses: a deficiency letter, a request to supplement, follow-up deposition questions, a motion to compel to consider (Rule 4:12 items above in Virginia). Do not state that objections are waived, or any other consequence, unless the user supplied the authority.
- **our_draft:** restate each request, answer each fully, make objections specific, get the client's oath and signature, check the deadline.
- **our_served:** supplementation or amended responses, with "verify the timing and any duty to supplement under the governing rules".
