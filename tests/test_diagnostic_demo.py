"""Unit tests for the educational feature-classification demonstration."""

import unittest
from src.diagnostic_demo import (
    classify_demo_features,
    get_demo_explanation,
)


class DiagnosticDemoTests(unittest.TestCase):
    def test_example_below_teaching_thresholds(self):
        result = classify_demo_features(14, 20, 90)
        self.assertEqual(result, "Lower-concern demo pattern")

    def test_example_above_teaching_thresholds(self):
        result = classify_demo_features(18, 20, 90)
        self.assertEqual(result, "Higher-concern demo pattern")

    def test_negative_feature_is_rejected(self):
        with self.assertRaises(ValueError):
            classify_demo_features(-1, 20, 90)

    def test_non_numeric_feature_is_rejected(self):
        with self.assertRaises(ValueError):
            classify_demo_features("unknown", 20, 90)

    def test_explanation_is_available(self):
        explanation = get_demo_explanation("Higher-concern demo pattern")
        self.assertIn("not evidence of cancer", explanation)


if __name__ == "__main__":
    unittest.main()
