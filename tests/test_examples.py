"""Consistency tests for the skill files, examples, and evals.

Run: python3 -m unittest discover -s tests -v
"""
import datetime as dt
import json
import os
import re
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))

import date_check as dc  # noqa: E402

PERSPECTIVES = {"opponent", "our_draft", "our_served", "neutral", None}
SEVERITIES = {"critical", "high", "medium", "low"}
CATEGORIES = {"legal_reasoning", "rule_violation", "fact_inconsistency", "deadline", "clerical", "citation", "other"}


def read(rel):
    with open(os.path.join(ROOT, rel), encoding="utf-8") as fh:
        return fh.read()


class Evals(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads(read("evals/evals.json"))

    def test_skill_name(self):
        self.assertEqual(self.data["skill_name"], "legal-document-review")

    def test_ids_unique(self):
        ids = [e["id"] for e in self.data["evals"]]
        self.assertEqual(len(ids), len(set(ids)))

    def test_every_perspective_is_covered(self):
        covered = {e["perspective"] for e in self.data["evals"]}
        self.assertEqual(covered, PERSPECTIVES)

    def test_files_exist(self):
        for e in self.data["evals"]:
            for rel in e["files"] + [e["input_file"]] + ([e["expected_output"]] if e["expected_output"] else []):
                self.assertTrue(os.path.isfile(os.path.join(ROOT, rel)), f"{e['id']}: missing {rel}")

    def test_fields_are_valid(self):
        for e in self.data["evals"]:
            self.assertIn(e["perspective"], PERSPECTIVES, e["id"])
            for f in e["must_find"]:
                self.assertIn(f["min_severity"], SEVERITIES, f"{e['id']}/{f['id']}")
                self.assertTrue(set(f["categories"]) <= CATEGORIES, f"{e['id']}/{f['id']}")

    def test_quote_strings_appear_verbatim_in_input(self):
        for e in self.data["evals"]:
            text = read(e["input_file"])
            for f in e["must_find"] + e.get("nice_to_find", []):
                for q in f["quote_contains"]:
                    self.assertIn(q, text, f"{e['id']}/{f['id']}: {q!r} not in {e['input_file']}")

    def test_must_find_ids_appear_in_expected_output(self):
        # Each must-find problem should be covered by the reference answer.
        for e in self.data["evals"]:
            if not e["expected_output"]:
                continue
            expected = read(e["expected_output"])
            for f in e["must_find"]:
                self.assertTrue(any(q in expected for q in f["quote_contains"]),
                                f"{e['id']}/{f['id']}: no quote string in {e['expected_output']}")


class ExampleFacts(unittest.TestCase):
    """The planted date errors are what the examples claim they are."""

    def test_nod_weekday_mismatch_is_detected(self):
        mentions = dc.find_dates(read("examples/deposition-notice/notice.txt"), "VA")
        mismatches = [m for m in mentions if m["weekday_mismatch"]]
        self.assertEqual(len(mismatches), 1)
        self.assertEqual(mismatches[0]["text"], "Monday, March 9, 2027")
        self.assertEqual(mismatches[0]["weekday"], "Tuesday")

    def test_nod_notice_is_short_of_supplied_order(self):
        r = dc.interval(dt.date(2027, 3, 2), dt.date(2027, 3, 9), "VA", min_days=14, method="mail")
        self.assertEqual(r["calendar_days"], 7)
        self.assertFalse(r["meets_min_calendar_days"])

    def test_nod_has_no_certificate_of_service(self):
        self.assertNotIn("CERTIFICATE OF SERVICE", read("examples/deposition-notice/notice.txt").upper())

    def test_answers_due_date_and_lateness(self):
        r = dc.due_date(dt.date(2027, 1, 4), 21, "mail", "VA")
        self.assertEqual(r["due_raw"], "2027-01-28")
        late = dc.interval(dt.date(2027, 1, 28), dt.date(2027, 2, 17), "VA")
        self.assertEqual(late["calendar_days"], 20)

    def test_answers_skip_number_six(self):
        nums = re.findall(r"^(\d+)\.\s+Answer:", read("examples/interrogatory-answers/answers.txt"), re.M)
        self.assertEqual(nums, ["1", "2", "3", "4", "5", "7", "8", "9", "10"])

    def test_bill_arithmetic(self):
        text = read("examples/medical-bill/statement.txt")
        lines = re.findall(r"^\d\d/\d\d/\d{4} .*\$(\d+\.\d\d)$", text, re.M)
        self.assertEqual(sum(float(x) for x in lines), 895.0)
        self.assertIn("Total charges:               $835.00", text)


class SkillFiles(unittest.TestCase):
    def test_frontmatter(self):
        text = read("SKILL.md")
        self.assertTrue(text.startswith("---\n"))
        front = text.split("---\n")[1]
        self.assertRegex(front, r"(?m)^name: legal-document-review$")
        self.assertRegex(front, r"(?m)^description: .{50,}")
        self.assertLess(len(text.splitlines()), 250)

    def test_referenced_files_exist(self):
        corpus = read("SKILL.md") + read("references/document-types.md")
        for rel in sorted(set(re.findall(r"`((?:references|scripts|examples|evals)/[\w./-]+)`", corpus))):
            self.assertTrue(os.path.exists(os.path.join(ROOT, rel.rstrip("/"))), rel)
        for name in sorted(set(re.findall(r"`checklists/([\w-]+\.md)`", corpus))):
            self.assertTrue(os.path.isfile(os.path.join(ROOT, "references", "checklists", name)), name)

    def test_every_checklist_is_indexed(self):
        index = read("references/document-types.md")
        for name in os.listdir(os.path.join(ROOT, "references", "checklists")):
            self.assertIn(f"checklists/{name}", index, name)


if __name__ == "__main__":
    unittest.main()
