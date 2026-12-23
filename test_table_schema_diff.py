import unittest
from table_schema_diff import compare


class HeaderTests(unittest.TestCase):
    def test_identical(self):
        self.assertTrue(compare(["id"], ["id"])["identical"])

    def test_insert_not_reorder(self):
        report = compare(["id", "amount"], ["id", "date", "amount"])
        self.assertEqual(report["added"], ["date"])
        self.assertEqual(report["moved"]["amount"], {"from": 1, "to": 2})
        self.assertFalse(report["shared_order_changed"])

    def test_reorder(self):
        self.assertTrue(compare(["x", "y"], ["y", "x"])["shared_order_changed"])

    def test_removed(self):
        self.assertEqual(compare(["a", "b"], ["a"])["removed"], ["b"])

    def test_invalid(self):
        for old in ([], ["x", "x"], [" "]):
            with self.subTest(old=old), self.assertRaises(ValueError):
                compare(old, ["y"])


if __name__ == "__main__":
    unittest.main()
