"""Your first independent task. This file stays outside unittest auto-discovery."""
import unittest
from validator import check, parse
from pathlib import Path

samples = Path(__file__).parent / "samples"


class MyFirstCase(unittest.TestCase):
    def test_zero_players_has_integer_type(self):
        spec = parse((samples / "spec.json").read_text(encoding="utf-8"))
        event = parse((samples / "retest.json").read_text(encoding="utf-8"))
        # TODO 1. Set player_count on this in-memory event to the number zero.
        # TODO 2. Assert your predicted status under the current TYPE-ONLY rules.
        # TODO 3. Add a second test using the string "0". Explain the difference.
        self.skipTest("Replace this line with your first prediction and assertion.")


if __name__ == "__main__":
    unittest.main()
