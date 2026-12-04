import unittest
from analisis import analizar


class AnalisisTests(unittest.TestCase):
    def test_resumen_basico(self):
        r = analizar({"evaluaciones": [12, 16], "asistencias": [70, 90]})
        self.assertEqual(r["promedio_evaluaciones"], 14.0)
        self.assertEqual(r["promedio_asistencia"], 80.0)

    def test_sin_datos(self):
        self.assertEqual(analizar({})["cantidad_evaluaciones"], 0)

    def test_rechaza_notas_fuera_de_rango(self):
        with self.assertRaises(ValueError):
            analizar({"evaluaciones": [21]})


if __name__ == "__main__":
    unittest.main()
