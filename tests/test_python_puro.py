import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "src"))

from python_puro import processar_temperaturas


class TestPythonPuro(unittest.TestCase):
    def test_minimo_media_maximo_por_estacao(self):
        with tempfile.TemporaryDirectory() as pasta:
            arquivo = Path(pasta) / "medicoes.txt"
            arquivo.write_text("Recife;10.0\nRecife;30.0\nRecife;26.0\nBelém;-5.0\n", encoding="utf-8")
            resultado = processar_temperaturas(arquivo)

        self.assertEqual(resultado, {"Belém": "-5.0 / -5.0 / -5.0", "Recife": "10.0 / 22.0 / 30.0"})


if __name__ == "__main__":
    unittest.main()
