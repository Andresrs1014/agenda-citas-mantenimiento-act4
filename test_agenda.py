import os
import tempfile
import unittest
from pathlib import Path

import agenda


class PruebasAgenda(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.mkdtemp()
        os.chdir(self.dir)
        agenda.ARCHIVO = Path("citas.json")

    def test_registrar_y_listar(self):
        agenda.registrar("Ana", "2026-11-30", "08:00")
        self.assertEqual(len(agenda.listar("2026-11-30")), 1)

    def test_no_permite_choques(self):
        agenda.registrar("Ana", "2026-11-30", "08:00")
        with self.assertRaises(ValueError):
            agenda.registrar("Luis", "2026-11-30", "08:00")

    def test_cancelar(self):
        agenda.registrar("Ana", "2026-11-30", "08:00")
        agenda.cancelar("2026-11-30", "08:00")
        self.assertEqual(agenda.listar("2026-11-30"), [])


if __name__ == "__main__":
    unittest.main()
