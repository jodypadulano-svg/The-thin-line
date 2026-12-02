import tempfile
import unittest
from pathlib import Path
from simulatore import explore

ROOT=Path(__file__).resolve().parents[2]

class TestSimulatore(unittest.TestCase):
    def run_game(self,code,**kw):
        with tempfile.TemporaryDirectory() as td:
            root=Path(td); (root/"game").mkdir()
            (root/"game"/"test_story.rpy").write_text(code,encoding="utf-8")
            return explore(root,entry="start",**kw)

    def test_alternative_and_requirements(self):
        r=self.run_game('''label start:
    menu:
        "A":
            $ corruption(3)
        "B":
            $ corruption(5)
    menu:
        "Locked" (corruption=6):
            $ corruption(100)
        "C" (corruption_max=3):
            $ corruption(1)
        "D":
            $ corruption(2)
    return
''')
        self.assertTrue(r["complete_for_model"])
        self.assertEqual(r["maxima_on_completed_states"]["corruption"]["value"],7)

    def test_secret_call_and_state(self):
        game='''label start:
    menu:
        "No":
            $ segna("secret", False)
        "Secret" (segreto=(0, 0, 1, 1)):
            $ corruption(100 - sara_corruption)
            $ segna("secret")
    call helper
    if fatto("secret") and sara_corruption >= 100:
        $ corruption(9)
    return
label helper:
    $ corruption(2)
    $ interest("josh", 50)
    return
'''
        a=self.run_game(game); b=self.run_game(game,allow_secrets=True)
        self.assertEqual(a["maxima_on_completed_states"]["corruption"]["value"],2)
        self.assertEqual(b["maxima_on_completed_states"]["corruption"]["value"],111)
        self.assertEqual(b["maxima_on_completed_states"]["josh"]["value"],100)

    def test_unknown_is_not_a_valid_path(self):
        r=self.run_game('''label start:
    menu:
        "Known":
            $ corruption(1)
        "Unknown":
            $ mystery()
            $ corruption(100)
    return
''')
        self.assertFalse(r["complete_for_model"])
        self.assertEqual(r["maxima_on_completed_states"]["corruption"]["value"],1)
        self.assertTrue(any("mystery" in k for k in r["blockers"]))

    def test_inline_comment_and_day_stop(self):
        r=self.run_game('''label start:
    call nuovo_giorno(1, "Monday")
    menu:
        "Hash # stays":  ## comment
            $ confidence(2)
    call nuovo_giorno(2, "Tuesday")
    $ confidence(20)
    return
''',until_day=1)
        self.assertEqual(r["maxima_on_completed_states"]["confidence"]["value"],22)

    def test_budget_is_not_complete(self):
        r=self.run_game('''label start:
    $ corruption(1)
    return
''',max_states=1)
        self.assertFalse(r["complete_for_model"])
        self.assertGreater(r["pending"],0)

    def test_real_day_one(self):
        r=explore(ROOT,entry="ep1_d1",until_day=1,max_states=50000)
        self.assertGreater(r["completed_states"],0,r["blockers"])
        self.assertEqual(r["maxima_on_completed_states"]["corruption"]["value"],0)
        self.assertEqual(r["maxima_on_completed_states"]["capa"]["value"],2)

if __name__=="__main__":
    unittest.main()
