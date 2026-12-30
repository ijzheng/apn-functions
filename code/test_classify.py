"""Regression tests for the two collections and the text input format."""

from collections import Counter
from pathlib import Path
import tempfile
import unittest

from classify import Field, classify


class ClassificationTests(unittest.TestCase):
    def test_report_tables(self):
        groups = classify()
        self.assertEqual(set(groups), {6, 8})
        self.assertEqual(Counter(map(len, groups[6].values())), {1: 1, 2: 1, 4: 1, 6: 1})
        self.assertEqual(Counter(map(len, groups[8].values())), {
            1: 5706, 2: 686, 3: 157, 4: 58, 5: 24, 6: 18,
            7: 7, 8: 9, 9: 1, 11: 2, 19: 1,
        })
        self.assertEqual(groups[6][((54, 42), (78, 21), (190, 1))], [2, 3, 5, 6])
        self.assertEqual(len(groups[8][((222, 85), (270, 170), (766, 1))]), 19)

    def test_affine_terms_and_missing_outputs(self):
        field = Field(6)
        self.assertEqual(field.spectrum("x + x^0"), ((0, 63), (4096, 1)))
        self.assertEqual(field.spectrum("x^3 + g*x"), field.spectrum("x^3"))

    def test_custom_file(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "sample.txt"
            path.write_text("# example\n\nx^3\nx^3 + g * x  # same spectrum\n", encoding="utf-8")
            self.assertEqual(list(classify(path, 6)[6].values()), [[3, 4]])
            with self.assertRaisesRegex(ValueError, "expected"):
                classify(path)
            path.write_text("[6]\nx^3\n[8]\nx^9\n", encoding="utf-8")
            self.assertEqual(set(classify(path, 8)), {8})
            path.write_text("[6]\nx^3\nunknown(x)\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "sample.txt:3: invalid term"):
                classify(path)


if __name__ == "__main__":
    unittest.main()
