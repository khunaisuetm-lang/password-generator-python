import math
import os
import string
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from passgen import generator as g


class GeneratorTests(unittest.TestCase):
    def test_length(self):
        for n in (8, 15, 16, 64):
            self.assertEqual(len(g.generate_password(n)), n)

    def test_has_all_classes(self):
        for _ in range(300):
            p = g.generate_password(8)
            self.assertTrue(any(c in string.ascii_lowercase for c in p))
            self.assertTrue(any(c in string.ascii_uppercase for c in p))
            self.assertTrue(any(c in string.digits for c in p))

    def test_symbols(self):
        for _ in range(300):
            p = g.generate_password(8, use_symbols=True)
            self.assertTrue(any(c in string.punctuation for c in p))

    def test_no_symbols_by_default(self):
        for _ in range(100):
            p = g.generate_password(20)
            self.assertTrue(p.isalnum())

    def test_passwords_differ(self):
        self.assertEqual(len({g.generate_password(16) for _ in range(100)}), 100)

    def test_validation(self):
        for bad in ("abc", "", "7", "65", "-5", None, "3.5"):
            with self.assertRaises(ValueError):
                g.validate_length(bad)
        self.assertEqual(g.validate_length(" 12 "), 12)

    def test_entropy(self):
        self.assertAlmostEqual(g.calculate_entropy(8, 62), 8 * math.log2(62))
        self.assertEqual(g.pool_size(False), 62)
        self.assertEqual(g.pool_size(True), 94)

    def test_strength_labels(self):
        self.assertEqual(g.describe_strength(40), "Weak")
        self.assertEqual(g.describe_strength(60), "Fair")
        self.assertEqual(g.describe_strength(90), "Strong")
        self.assertEqual(g.describe_strength(120), "Very strong")


if __name__ == "__main__":
    unittest.main()
