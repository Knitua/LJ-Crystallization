"""Regression tests for the two shipped records. All mutations stay in memory."""
from copy import deepcopy
import json
from pathlib import Path
import unittest

from audit import check_record


def corruptions(record):
    """Yield single faults, starting each case from the original record."""
    for fault in ("missing tails", "one tail", "extra tail", "reversed tails",
                  "wrong start", "empty bounds", "one bound", "negative bound",
                  "compensated counts", "unknown side", "missing box",
                  "zero lower bound", "wrong margin kind", "wrong endpoint"):
        bad = deepcopy(record)
        tails, profiles, margins = bad["tails"], bad["profiles"], bad["margins"]
        match fault:
            case "missing tails":
                tails.clear()
            case "one tail":
                tails.pop()
            case "extra tail":
                tails.append(tails[-1])
            case "reversed tails":
                tails.reverse()
            case "wrong start":
                tails[1]["from_s"] = "99"
            case "empty bounds":
                tails[0]["half"].clear()
            case "one bound":
                tails[1]["half"].pop()
            case "negative bound":
                tails[0]["half"][0] = "-1"
            case "compensated counts":
                # Keep the sum for one side unchanged.
                assert profiles[0]["side"] == profiles[1]["side"]
                profiles[0]["leaves"] += 1
                profiles[1]["leaves"] -= 1
            case "unknown side":
                profiles.append(dict(profiles[0], side=2))
            case "missing box":
                margins[0]["cover"].pop()
            case "zero lower bound":
                profiles[0]["cover"][0]["lower"] = "0"
            case "wrong margin kind":
                margins[1]["kind"] = "outer"
            case "wrong endpoint":
                margins[2]["right"] = "2"
        yield fault, bad


class AuditTests(unittest.TestCase):
    def test_certificates(self):
        for bits in (224, 320):
            path = Path(__file__).with_name(f"shifted{bits}.json")
            record = json.loads(path.read_bytes())
            with self.subTest(bits=bits, case="original"):
                self.assertEqual(record["bits"], bits)
                check_record(record)
            for fault, bad in corruptions(record):
                with self.subTest(bits=bits, case=fault):
                    with self.assertRaises(AssertionError):
                        check_record(bad)


if __name__ == "__main__":
    unittest.main()
