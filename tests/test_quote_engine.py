import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from quote_engine import premium_rate, quote_cargo  # noqa: E402


class TestQuoteEngine(unittest.TestCase):
    def test_scenario_a_lowest_risk(self):
        # Monterrey -> Mexico City (route 1) with food (cargo 1): minimum rate 0.10%
        r = quote_cargo("Monterrey", "Ciudad de Mexico", 10_000_000, "MXN", "alimentos")
        self.assertEqual(r["tasa_prima"], "0.10%")
        self.assertEqual(r["costo_estimado"], "10,000.00 MXN")

    def test_scenario_b_highest_risk(self):
        # Puebla -> Veracruz (route 5) with electronics (cargo 5): rate capped at 0.50%
        r = quote_cargo("Puebla", "Veracruz", 1_000_000, "MXN", "electronicos")
        self.assertEqual(r["tasa_prima"], "0.50%")
        self.assertEqual(r["costo_estimado"], "5,000.00 MXN")

    def test_aliases_and_reversed_route(self):
        r = quote_cargo("CDMX", "mty", 100, "usd", "papel")
        self.assertEqual(r["factor_riesgo_ruta"], 1)
        self.assertEqual(r["moneda"], "USD")

    def test_rate_is_clamped(self):
        self.assertAlmostEqual(premium_rate(1, 1), 0.10)
        self.assertAlmostEqual(premium_rate(3, 3), 0.30)
        self.assertAlmostEqual(premium_rate(5, 5), 0.50)


if __name__ == "__main__":
    unittest.main()
