"""Check the hand-counted Gauges exercise 1 reference before worksheet trials."""

import json
from pathlib import Path
import unittest


class TwoSiteReference(unittest.TestCase):
    def test_assignments_at_equal_total(self):
        data = json.loads(Path(__file__).with_name("two_sites.json").read_text(encoding="utf-8"))
        inlet = ["Inlet", "W1", 8, "h", 600]
        outlet = ["Outlet", "W2", 8, "h", 600]
        self.assertEqual(data["columns"], ["site", "order", "quantity", "unit", "usd"])
        self.assertEqual(data["orders"], [inlet, outlet])
        self.assertEqual(data["estimate_basis"], "P1")
        self.assertEqual(data["order_revision"], "O2")

        trials = {
            "correct": ([inlet, outlet], "matched"),
            "swapped": ([["Inlet", "W2", *inlet[2:]], ["Outlet", "W1", *outlet[2:]]], "unmatched"),
            "reordered": ([outlet, inlet], "matched"),
            "duplicate_inlet": ([inlet, inlet], "duplicate Inlet, missing Outlet"),
            "case": ([["Inlet", "w1", 8, "h", 600], outlet], "unmatched"),
            "wildcard": ([["Inlet", "W*", 8, "h", 600], outlet], "unmatched"),
            "wrong_unit": ([["Inlet", "W1", 8, "days", 600], outlet], "unit mismatch"),
            "unequal_portions": ([[*inlet[:4], 700], [*outlet[:4], 500]], "amount mismatch"),
            "missing": ([inlet, outlet], "open"),
            "stale": ([inlet, outlet], "open"),
            "ambiguous": ([inlet, outlet], "open"),
        }
        self.assertEqual(data["cases"].keys(), trials.keys())
        orders = [inlet[:2], outlet[:2]]
        for name, (rows, finding) in trials.items():
            with self.subTest(case=name):
                case = data["cases"][name]
                expected = case["expect"]
                self.assertEqual(case["estimate"], rows)
                self.assertEqual(sum(row[4] for row in rows), 1200)
                self.assertEqual(expected["usd"], 1200)
                self.assertEqual(expected["finding"], finding)
                if finding == "open":
                    self.assertEqual(case["order_support"], name)
                    self.assertIsNone(expected["per_estimate_key"])
                    self.assertIsNone(expected["per_order_key"])
                else:
                    self.assertEqual(case["order_support"], "current")
                    keys = [row[:2] for row in rows]
                    self.assertEqual(expected["per_estimate_key"], [orders.count(key) for key in keys])
                    self.assertEqual(expected["per_order_key"], [keys.count(key) for key in orders])


if __name__ == "__main__":
    unittest.main()
