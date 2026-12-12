import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import report


class SummarizeTest(unittest.TestCase):
    def test_groups_orders_by_region(self):
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "orders.csv")
            with open(path, "w", encoding="utf-8", newline="") as f:
                f.write("id,date,region,amount,status\n"
                        "A0001,2026-09-01,east,100.00,paid\n"
                        "A0002,2026-09-02,east,50.50,paid\n"
                        "A0003,2026-09-02,west,20.00,paid\n")
            regions = report.summarize(path)
        self.assertEqual(regions["east"]["orders"], 2)
        self.assertEqual(regions["east"]["gross"], 15050)
        self.assertEqual(regions["west"]["gross"], 2000)

    def test_render_ends_with_total(self):
        text = report.render({"east": {"orders": 1, "gross": 1000, "tax": 0}})
        self.assertTrue(text.splitlines()[-1].startswith("total"))


if __name__ == "__main__":
    unittest.main()
