"""Unit tests for scripts/date_check.py. Run: python3 -m unittest discover -s tests -v"""
import contextlib
import datetime as dt
import io
import json
import os
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))

import date_check as dc  # noqa: E402


def d(y, m, day):
    return dt.date(y, m, day)


class WeekdayMentions(unittest.TestCase):
    def test_weekday_mismatch_month_first(self):
        [m] = dc.find_dates("Date: Monday, March 9, 2027")
        self.assertEqual(m["iso"], "2027-03-09")
        self.assertEqual(m["weekday"], "Tuesday")
        self.assertEqual(m["claimed_weekday"], "Monday")
        self.assertTrue(m["weekday_mismatch"])

    def test_matching_weekday_is_not_flagged(self):
        [m] = dc.find_dates("on Tuesday, March 9, 2027 at 10:00 a.m.")
        self.assertFalse(m["weekday_mismatch"])
        self.assertEqual(m["flags"], [])

    def test_parenthetical_weekday_after_date(self):
        [m] = dc.find_dates("March 9, 2027 (Monday)")
        self.assertTrue(m["weekday_mismatch"])

    def test_abbreviations(self):
        [m] = dc.find_dates("Tues., Mar. 9th, 2027")
        self.assertEqual(m["iso"], "2027-03-09")
        self.assertFalse(m["weekday_mismatch"])

    def test_day_of_form(self):
        [m] = dc.find_dates("Entered this 2nd day of March, 2027.")
        self.assertEqual(m["iso"], "2027-03-02")
        self.assertEqual(m["weekday"], "Tuesday")

    def test_numeric_and_iso_forms(self):
        found = dc.find_dates("Served 3/9/2027; hearing 2027-03-23.")
        self.assertEqual([m["iso"] for m in found], ["2027-03-09", "2027-03-23"])

    def test_invalid_calendar_date(self):
        [m] = dc.find_dates("Response due February 30, 2027.")
        self.assertTrue(m["invalid"])
        self.assertIn("not a real calendar date", m["flags"])

    def test_case_number_is_not_a_date(self):
        self.assertEqual(dc.find_dates("Case No. CL27-000418"), [])

    def test_line_numbers_and_order(self):
        found = dc.find_dates("first line\nJune 12, 2026\nthird\n1/4/2027")
        self.assertEqual([m["line"] for m in found], [2, 4])

    def test_weekend_flag(self):
        [m] = dc.find_dates("Saturday, March 6, 2027")
        self.assertFalse(m["weekday_mismatch"])
        self.assertTrue(any(f.startswith("weekend") for f in m["flags"]))


class Holidays(unittest.TestCase):
    # Ported from the source calendar tests.
    def test_memorial_day_2026_in_both_lists(self):
        self.assertTrue(dc.holiday_names(d(2026, 5, 25)))
        self.assertTrue(dc.holiday_names(d(2026, 5, 25), "VA"))

    def test_va_day_after_thanksgiving_2026(self):
        self.assertTrue(dc.holiday_names(d(2026, 11, 27), "VA"))
        self.assertEqual(dc.holiday_names(d(2026, 11, 27)), [])

    def test_va_christmas_eve_2026(self):
        self.assertTrue(dc.holiday_names(d(2026, 12, 24), "VA"))
        self.assertEqual(dc.holiday_names(d(2026, 12, 24), "FEDERAL"), [])

    def test_lee_jackson_is_flagged_with_verify_note(self):
        names = dc.holiday_names(d(2026, 1, 16), "VA")
        self.assertEqual(len(names), 1)
        self.assertIn("removed", names[0])
        self.assertEqual(dc.holiday_names(d(2026, 1, 16), "FEDERAL"), [])

    def test_observed_juneteenth_2027_saturday(self):
        # June 19, 2027 is a Saturday; observed Friday June 18.
        self.assertTrue(dc.holiday_names(d(2027, 6, 18)))
        self.assertEqual(dc.holiday_names(d(2027, 6, 19)), [])

    def test_new_year_observed_in_prior_year(self):
        # January 1, 2022 was a Saturday; observed Friday December 31, 2021.
        self.assertTrue(dc.holiday_names(d(2021, 12, 31)))

    def test_next_court_day(self):
        self.assertEqual(dc.next_court_day(d(2026, 1, 1), "VA"), d(2026, 1, 2))
        self.assertEqual(dc.next_court_day(d(2026, 4, 25), "VA"), d(2026, 4, 27))
        self.assertEqual(dc.next_court_day(d(2026, 4, 22), "VA"), d(2026, 4, 22))


class Intervals(unittest.TestCase):
    def test_short_notice_against_user_supplied_minimum(self):
        r = dc.interval(d(2027, 3, 2), d(2027, 3, 9), "VA", min_days=14)
        self.assertEqual(r["calendar_days"], 7)
        self.assertEqual(r["court_days"], 5)
        self.assertFalse(r["meets_min_calendar_days"])
        self.assertEqual(r["shortfall_days"], 7)

    def test_mail_note_is_conditional_for_va(self):
        r = dc.interval(d(2027, 3, 2), d(2027, 3, 9), "VA", min_days=14, method="mail")
        self.assertEqual(r["service_days_if_rule_1_7_applies"], 3)
        self.assertEqual(r["min_days_if_rule_1_7_applies"], 17)
        self.assertTrue(any("verify" in n for n in r["notes"]))

    def test_no_method_addition_outside_va(self):
        r = dc.interval(d(2027, 3, 2), d(2027, 3, 9), "MD", method="mail")
        self.assertNotIn("service_days_if_rule_1_7_applies", r)
        self.assertTrue(any("Supply the governing rule" in n for n in r["notes"]))

    def test_rule_1_7_table(self):
        self.assertEqual(dc.service_days_added("mail", "VA")[0], 3)
        self.assertEqual(dc.service_days_added("email", "VA")[0], 0)
        self.assertEqual(dc.service_days_added("overnight", "VA")[0], 1)
        self.assertIsNone(dc.service_days_added("mail", "DC"))


class DueDates(unittest.TestCase):
    def test_interrogatory_answers_served_by_mail(self):
        r = dc.due_date(d(2027, 1, 4), 21, "mail", "VA")
        self.assertEqual(r["service_days_added"], 3)
        self.assertEqual(r["due_raw"], "2027-01-28")
        self.assertEqual(r["due_raw_weekday"], "Thursday")

    def test_weekend_due_date_reports_roll_forward_with_verify(self):
        r = dc.due_date(d(2027, 3, 6), 21, None, "VA")
        self.assertEqual(r["due_raw"], "2027-03-27")
        self.assertEqual(r["next_court_day_if_rolled"], "2027-03-29")
        self.assertTrue(any("verify" in n for n in r["notes"]))


class Cli(unittest.TestCase):
    def run_cli(self, *argv):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            code = dc.main(list(argv))
        return code, buf.getvalue()

    def test_scan_json(self):
        with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False, encoding="utf-8") as fh:
            fh.write("Date: Monday, March 9, 2027\nDated: March 2, 2027\n")
            path = fh.name
        try:
            code, out = self.run_cli("scan", path, "--jurisdiction", "VA", "--json")
        finally:
            os.unlink(path)
        self.assertEqual(code, 0)
        data = json.loads(out)
        self.assertEqual(sum(1 for m in data["dates"] if m["weekday_mismatch"]), 1)

    def test_weekday_claimed(self):
        code, out = self.run_cli("weekday", "2027-03-09", "--claimed", "Monday", "--json")
        self.assertEqual(code, 0)
        self.assertTrue(json.loads(out)["weekday_mismatch"])

    def test_interval_text_output(self):
        code, out = self.run_cli("interval", "--start", "2027-03-02", "--end", "2027-03-09", "--min-days", "14")
        self.assertEqual(code, 0)
        self.assertIn("calendar_days: 7", out)
        self.assertIn("shortfall_days: 7", out)


if __name__ == "__main__":
    unittest.main()
