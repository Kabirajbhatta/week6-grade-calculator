import unittest

from grade_calculator import calculate_average, letter_grade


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


if __name__ == "__main__":
    unittest.main()
