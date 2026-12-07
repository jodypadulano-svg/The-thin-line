import json
import tempfile
import unittest
from pathlib import Path
from genera_grafo import generate


class TestGrafo(unittest.TestCase):
    def test_condizioni_menu_effetti_e_chiamate(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            game = root / 'game' / 'episodio2'
            game.mkdir(parents=True)
            (game / 'ep2_giorno25.rpy').write_text('''label ep2_d25:
    if fatto("test"):
        call extra
    else:
        menu:
            "Yes" (corruption=10):
                $ corruption(2)
            "No":
                jump extra
    return
label extra:
    call expression target
    return
''', encoding='utf-8')
            ep3 = root / 'game' / 'episodio3'
            ep3.mkdir()
            (ep3 / 'ep3_giorno29.rpy').write_text('label ep3_d29:\n    return\n', encoding='utf-8')
            out = root / 'output'
            generate(root, out)
            data = json.loads((out / 'grafo.json').read_text(encoding='utf-8'))
            self.assertEqual(data['days'], [25, 29])
            flow = next(f for f in data['flows'] if f['label'] == 'ep2_d25')
            self.assertEqual({c['kind'] for c in flow['calls']}, {'call', 'jump'})
            self.assertTrue(any(n['kind'] == 'effect' and 'corruption(2)' in n['text'] for n in flow['nodes']))
            self.assertTrue(any(n['kind'] == 'choice' and 'corruption=10' in n['text'] for n in flow['nodes']))
            self.assertTrue(any(e['caption'] == 'No' for e in flow['edges']))
            self.assertTrue((out / 'giorno-25.md').is_file())
            self.assertTrue((out / 'giorno-29.md').is_file())
            extra = next(f for f in data['flows'] if f['label'] == 'extra')
            self.assertIsNone(extra['calls'][0]['target'])


if __name__ == '__main__':
    unittest.main()
