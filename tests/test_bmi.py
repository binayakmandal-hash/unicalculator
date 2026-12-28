"""Focused tests for UniCalculator's input and BMI behaviour."""
import unittest
from app import app, bmi


class BmiAgeSafetyTests(unittest.TestCase):
    def test_under_20_does_not_show_numeric_bmi_or_adult_category(self):
        with app.test_request_context("/", method="POST", data={
            "age": "17",
            "gender": "male",
            "unit": "metric",
            "cm": "170",
            "kg": "65",
        }):
            result = bmi()

        self.assertEqual(result[0], ("BMI", "Not displayed"))
        self.assertIn("age- and sex-specific growth charts", result[1][1])
        self.assertNotIn("Category", [label for label, _ in result])

    def test_adult_bmi_calculation_is_unchanged(self):
        with app.test_request_context("/", method="POST", data={
            "age": "20",
            "gender": "male",
            "unit": "metric",
            "cm": "170",
            "kg": "65",
        }):
            result = bmi()

        self.assertEqual(result[0][0], "BMI")
        self.assertEqual(result[0][1], "22.5")
        self.assertEqual(result[1][0], "Category")


if __name__ == "__main__":
    unittest.main()
