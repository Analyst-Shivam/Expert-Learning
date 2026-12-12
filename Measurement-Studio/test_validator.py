import unittest
from pathlib import Path
from validator import check, parse

samples = Path(__file__).parent / "samples"


def example(name):
    return parse((samples / (name + ".json")).read_text(encoding="utf-8"))


class TestChecker(unittest.TestCase):
    def setUp(self):
        self.spec = example("spec")
        self.event = example("retest")
        self.props = self.event["event_properties"]

    def result(self):
        return check(self.spec, self.event)

    def test_reference_pair(self):
        result = check(self.spec, example("capture"))
        self.assertEqual(result["status"], "FAIL")
        self.assertEqual([(f["field"], f["issue"]) for f in result["findings"]],
                         [("venue_id", "missing"), ("player_count", "wrong_type")])

    def test_valid_false(self):
        self.assertEqual(self.result(), {"status": "PASS", "findings": []})

    def test_boolean_is_not_integer(self):
        self.props["player_count"] = True
        self.assertEqual(self.result()["status"], "FAIL")

    def test_optional_missing(self):
        del self.props["source"]
        self.assertEqual(self.result()["status"], "PASS")

    def test_null_is_present(self):
        self.props["source"] = None
        self.assertEqual(self.result()["findings"][0]["observed"], "null")

    def test_extra_field(self):
        self.props["screen"] = "Pitch"
        self.assertEqual(self.result()["status"], "REVIEW")

    def test_failure_beats_review(self):
        del self.props["is_weekend"]
        self.props["screen"] = "Pitch"
        self.assertEqual(self.result()["status"], "FAIL")

    def test_event_case_matters(self):
        self.event["event_type"] = "slot selected"
        self.assertEqual(self.result()["findings"][0]["issue"], "wrong_event")

    def test_no_properties(self):
        self.event.pop("event_properties")
        self.assertEqual(len(self.result()["findings"]), 3)

    def test_bad_shape(self):
        for raw in [[], {}, {"event_type": "Slot Selected", "event_properties": []}]:
            with self.subTest(raw=raw), self.assertRaises(ValueError):
                check(self.spec, raw)

    def test_bad_json(self):
        for text in ['{"x":', '{"x":1, "x":2}', 'NaN', '1e1000']:
            with self.subTest(text=text), self.assertRaises(ValueError):
                parse(text)

    def test_rule_not_understood(self):
        self.spec["required"]["venue_id"] = "strng"
        with self.assertRaises(ValueError):
            self.result()

    def test_duplicate_rule(self):
        self.spec["optional"]["venue_id"] = "string"
        with self.assertRaises(ValueError):
            self.result()

    def test_numbers_and_containers(self):
        spec = {"event_type": "Play", "required": {"price": "number", "tags": "array", "meta": "object"}}
        raw = {"event_type": "Play", "event_properties": {"price": 5, "tags": [], "meta": {}}}
        self.assertEqual(check(spec, raw)["status"], "PASS")
        raw["event_properties"]["price"] = True
        self.assertEqual(check(spec, raw)["status"], "FAIL")


if __name__ == "__main__":
    unittest.main()
