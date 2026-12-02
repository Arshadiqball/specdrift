import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import specdrift

CHECKS = [
    {"id": "tests", "key": "tests_pass", "equals": True},
    {"id": "readme", "key": "readme", "equals": "present"},
]

class SpecDriftTests(unittest.TestCase):
    def test_matching_world_is_in_sync(self):
        specdrift.assert_in_sync(CHECKS, {"tests_pass": True, "readme": "present"})

    def test_reports_only_failed_checks(self):
        failed = specdrift.evaluate(CHECKS, {"tests_pass": False, "readme": "present"})
        self.assertEqual(failed, ["tests"])

    def test_assert_raises_on_drift(self):
        with self.assertRaises(RuntimeError):
            specdrift.assert_in_sync(CHECKS, {"tests_pass": True, "readme": "missing"})

    def test_missing_key_counts_as_drift(self):
        self.assertEqual(specdrift.evaluate(CHECKS, {}), ["tests", "readme"])

    def test_empty_checks_rejected(self):
        with self.assertRaises(ValueError):
            specdrift.evaluate([], {"a": 1})

if __name__ == "__main__":
    unittest.main()
