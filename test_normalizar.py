import unittest
from normalizar import preparar_direccion, preparar_registros


class PreparacionTests(unittest.TestCase):
    def test_variantes(self):
        for original, esperado in [
            ("calle 123 # 45-67", "CL 123 45 67"),
            ("CRA234 No. 56-78", "KR 234 56 78"),
            ("Av. Carrera 234 No. 56-78", "AK 234 56 78"),
            ("avenida calle 123 # 45-67", "AC 123 45 67"),
            ("diagonal 123 bis sur # 45-67", "DG 123 BIS SUR 45 67"),
            ("transversal 123 # 45-67", "TV 123 45 67"),
        ]:
            with self.subTest(original=original):
                r = preparar_direccion(original)
                self.assertEqual(r["normalizada"], esperado)
                self.assertEqual(r["estado"], "preparada")

    def test_faltantes_y_tipo(self):
        for valor in [None, "", "  "]:
            self.assertEqual(preparar_direccion(valor)["motivo"], "vacia")
        for valor in [123, float("nan")]:
            self.assertEqual(preparar_direccion(valor)["motivo"], "tipo_no_texto")

    def test_revision_sin_eliminar(self):
        entradas = [{"id": "SINTETICO-A", "direccion": "Vereda Ejemplo km 9"},
                    {"id": "SINTETICO-B", "direccion": "Lugar Ejemplo 123"}]
        salida = preparar_registros(entradas)
        self.assertEqual(len(salida), len(entradas))
        self.assertEqual([x["id"] for x in salida], [x["id"] for x in entradas])
        self.assertEqual(salida[0]["motivo"], "rural")
        self.assertEqual(salida[1]["motivo"], "prefijo_no_reconocido")
        self.assertNotIn("estado", entradas[0])

    def test_no_reemplazar_fragmentos(self):
        self.assertEqual(preparar_direccion("CALLE 123 NORTE 45 67")["normalizada"],
                         "CL 123 NORTE 45 67")
        self.assertEqual(preparar_direccion("CALLEJON 123")["motivo"], "prefijo_no_reconocido")

    def test_tildes_y_espacios(self):
        self.assertEqual(preparar_direccion("  cálle   123  # 45 - 67 ")["normalizada"],
                         "CL 123 45 67")


if __name__ == "__main__":
    unittest.main()
