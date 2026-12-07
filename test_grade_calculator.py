import unittest

from grade_calculator import calculate_average, letter_grade, validate_score


class GradeCalculatorTests(unittest.TestCase):
    def test_calculate_average(self):
        self.assertEqual(calculate_average([70, 80, 90]), 80)

    def test_letter_grade_boundaries(self):
        cases = {
            85: "HD",
            75: "D",
            65: "C",
            50: "P",
            49.9: "F",
        }
        for score, expected in cases.items():
            with self.subTest(score=score):
                self.assertEqual(letter_grade(score), expected)

    def test_validate_score_accepts_boundaries(self):
        self.assertEqual(validate_score(0), 0)
        self.assertEqual(validate_score(100), 100)

    def test_validate_score_rejects_out_of_range_values(self):
        for score in (-1, 100.1):
            with self.subTest(score=score):
                with self.assertRaises(ValueError):
                    validate_score(score)

    def test_average_requires_a_score(self):
        with self.assertRaises(ValueError):
            calculate_average([])


if __name__ == "__main__":
    unittest.main()
