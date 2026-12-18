"""Test dell'analizzatore dei buchi di CG (tools/continuity/buchi_cg.py)."""
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import buchi_cg  # noqa: E402

CG = '    $ cg("x", "images/cg/ep3/d32_g1_jessica.webp")\n'


def analizza(testo, note=None):
    with tempfile.NamedTemporaryFile("w", suffix=".rpy", delete=False, encoding="utf-8") as f:
        f.write(testo)
    try:
        chiamate, uscite = {}, {}
        return buchi_cg.analizza(f.name, 3, chiamate, uscite, note), chiamate, uscite
    finally:
        os.unlink(f.name)


class TestBuchiCG(unittest.TestCase):
    def test_nero_dopo_via_cg(self):
        b, _, _ = analizza("label a:\n" + CG + "    $ via_cg()\n    n \"1\"\n    n \"2\"\n    n \"3\"\n    return\n")
        self.assertEqual([x[3] for x in b], [3])

    def test_ramo_di_menu_riparte_dallo_stato_del_menu(self):
        testo = ("label a:\n" + CG + "    menu:\n        \"Uno\":\n            $ via_cg()\n            return\n"
                 "        \"Due\":\n            n \"1\"\n            n \"2\"\n            n \"3\"\n    n \"4\"\n    return\n")
        b, _, _ = analizza(testo)
        self.assertEqual(b, [])

    def test_cg_con_file_calcolato(self):
        testo = "label a:\n    $ cg(\"x \" + d35_abito(), d35_img(\"r1\"))\n    n \"1\"\n    n \"2\"\n    n \"3\"\n    return\n"
        b, _, _ = analizza(testo)
        self.assertEqual(b, [])

    def test_stato_in_uscita_dalla_label_chiamata(self):
        _, _, uscite = analizza("label b:\n" + CG + "    return\n")
        b, _, _ = analizza("label a:\n    $ via_cg()\n    call b\n    n \"1\"\n    n \"2\"\n    n \"3\"\n    return\n", note=uscite)
        self.assertEqual(b, [])

    def test_scena_nsfw_registrata_come_chiamata(self):
        _, chiamate, _ = analizza("label a:\n" + CG + "    call scena_nsfw(\"d36_spinning\")\n    return\n")
        self.assertEqual(chiamate.get("nsfw_d36_spinning"), ["cg"])


if __name__ == "__main__":
    unittest.main()
