import unittest
from scenarios import scenarios


class ScenarioTests(unittest.TestCase):
    def test_sample_comparison(self):
        values = list(scenarios().values())
        self.assertEqual([row["support"] for row in values], [6, 12, 30])
        self.assertAlmostEqual(values[2]["precision"], 2 / 11)
        self.assertEqual(values[0]["recall"], values[2]["recall"])
