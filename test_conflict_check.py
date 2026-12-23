import json
import unittest
from pathlib import Path

import conflict_check as cc


class ConflictCheckTest(unittest.TestCase):
    def setUp(self):
        self.cases, self.answers = cc.build_cases()
        self.perfect = {i: a["conflict"] for i, a in self.answers.items()}

    def test_36_distinct_cases_half_with_a_conflict(self):
        self.assertEqual(len({tuple(c.values()) for c in self.cases.values()}), 36)
        self.assertEqual(sum(self.perfect.values()), 18)

    def test_published_file_matches_the_code(self):
        published = json.loads((Path(cc.__file__).parent / "cases.json").read_text(encoding="utf-8"))
        self.assertEqual(published, self.cases)

    def test_number_baseline_only_catches_quantities(self):
        result = cc.score(self.answers, cc.number_baseline(self.cases))
        self.assertEqual(result["all"], {"cases": 36, "caught": 6, "missed": 12, "false_alarms": 0})
        self.assertEqual(result["quantity"]["caught"], 6)

    def test_hard_set_has_24_cases_half_with_a_conflict_and_is_published(self):
        cases, answers = cc.build_hard_cases()
        self.assertEqual(len({c["summary"] for c in cases.values()}), 24)
        self.assertEqual(sum(a["conflict"] for a in answers.values()), 12)
        published = json.loads((Path(cc.__file__).parent / "cases_hard.json").read_text(encoding="utf-8"))
        self.assertEqual(published, cases)

    def test_perfect_and_always_true_answers(self):
        self.assertEqual(cc.score(self.answers, self.perfect)["all"]["missed"], 0)
        self.assertEqual(cc.score(self.answers, dict.fromkeys(self.cases, True))["all"]["false_alarms"], 18)

    def test_incomplete_or_malformed_answers_are_refused(self):
        missing = dict(list(self.perfect.items())[1:])
        for bad in ({}, [], missing, {**self.perfect, "T37": True}, {**self.perfect, "T01": 1}):
            with self.assertRaises(ValueError):
                cc.score(self.answers, bad)
        with self.assertRaises(ValueError):
            cc.load_answers('{"T01": true, "T01": false}')


if __name__ == "__main__":
    unittest.main()
