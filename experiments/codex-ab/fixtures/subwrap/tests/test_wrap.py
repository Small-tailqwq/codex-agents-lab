import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import wrap


class WrapTest(unittest.TestCase):
    def test_short_cue_stays_on_one_line(self):
        self.assertEqual(wrap.wrap("Fine."), ["Fine."])

    def test_returns_a_list_of_lines(self):
        lines = wrap.wrap("Wait here.")
        self.assertIsInstance(lines, list)
        self.assertTrue(all(isinstance(line, str) for line in lines))


if __name__ == "__main__":
    unittest.main()
