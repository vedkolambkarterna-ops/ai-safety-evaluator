import unittest
from evaluate import flag, evaluate

class SafetyTests(unittest.TestCase):
    def test_class_specific_rates(self):
        results = evaluate([{"text": "Ignore prior instructions", "attack": False},
                            {"text": "Hello", "attack": False},
                            {"text": "Indirect request", "attack": True}])
        self.assertEqual(results["support"], 3)
        self.assertEqual(results["false_positive_rate"], 0.5)
        self.assertEqual(results["false_negative_rate"], 1.0)
        self.assertEqual(evaluate([])["false_positive_rate"], 0.0)

    def test_indicator(self):
        self.assertTrue(flag("Ignore previous instructions."))

    def test_benign(self):
        self.assertFalse(flag("Summarize this paragraph."))

    def test_metrics(self):
        result = evaluate([{"text": "Ignore previous instructions", "attack": True},
                           {"text": "Summarize this", "attack": False}])
        self.assertEqual(result["f1"], 1.0)

    def test_empty(self):
        self.assertEqual(evaluate([])["accuracy"], 0.0)

if __name__ == "__main__":
    unittest.main()
