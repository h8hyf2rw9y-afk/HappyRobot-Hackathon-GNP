import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from cotizador import cotizar_carga, tasa_prima  # noqa: E402


class TestCotizador(unittest.TestCase):
    def test_escenario_a_riesgo_minimo(self):
        # Monterrey -> CDMX (ruta 1) con alimentos (mercancia 1): tasa minima 0.10%
        r = cotizar_carga("Monterrey", "Ciudad de Mexico", 10_000_000, "MXN", "alimentos")
        self.assertEqual(r["tasa_prima"], "0.10%")
        self.assertEqual(r["costo_estimado"], "10,000.00 MXN")

    def test_escenario_b_riesgo_maximo(self):
        # Puebla -> Veracruz (ruta 5) con electronicos (mercancia 5): tasa topada en 0.50%
        r = cotizar_carga("Puebla", "Veracruz", 1_000_000, "MXN", "electronicos")
        self.assertEqual(r["tasa_prima"], "0.50%")
        self.assertEqual(r["costo_estimado"], "5,000.00 MXN")

    def test_alias_y_ruta_invertida(self):
        r = cotizar_carga("CDMX", "mty", 100, "usd", "papel")
        self.assertEqual(r["factor_riesgo_ruta"], 1)
        self.assertEqual(r["moneda"], "USD")

    def test_tasa_acotada(self):
        self.assertAlmostEqual(tasa_prima(1, 1), 0.10)
        self.assertAlmostEqual(tasa_prima(3, 3), 0.30)
        self.assertAlmostEqual(tasa_prima(5, 5), 0.50)


if __name__ == "__main__":
    unittest.main()
