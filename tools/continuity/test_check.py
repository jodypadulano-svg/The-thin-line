import unittest
from check import count_line, facts, affected, hardcoded_partner, chat_outside_sessions, wrong_weekday

class ContinuityTests(unittest.TestCase):
    def test_exact_line(self):
        self.assertEqual(count_line("  old\nnew\nolder\n", "old"), 1)
    def test_flags(self):
        self.assertEqual(facts("segna('a')\nfatto('b')"), ({"a"}, {"b"}))
    def test_transitive(self):
        scenes = [{"id":"a","files":["a"]},{"id":"b","files":["b"],"depends_on":["a"]},{"id":"c","files":["c"],"depends_on":["b"]}]
        self.assertEqual(affected({"a"},scenes), {"a","b","c"})
    def test_unrelated(self):
        self.assertEqual(affected({"z"}, []), set())
    def test_flags_ignore_comments_and_dynamic(self):
        self.assertEqual(facts("## fatto('x')\nfatto('bacio_')\nfatto('chat_a')"), (set(), set()))
    def test_hardcoded_partner(self):
        self.assertEqual(len(hardcoded_partner("f", 'c "Hi Josh."\nc "Hi [nome_compagno]."')), 1)
    def test_chat_outside_sessions(self):
        line = 'discorso("x", "k", 1, orario=(17 * 60, 20 * 60))'
        self.assertEqual(len(chat_outside_sessions("f", line, [(22 * 60, 23 * 60)])), 1)
        self.assertEqual(chat_outside_sessions("f", line, [(18 * 60, 19 * 60)]), [])
    def test_wrong_weekday(self):
        text = 'call nuovo_giorno(15, "X")\n$ vai("casa", "Home — Monday evening")\n$ vai("casa", "Home — Tuesday")'
        self.assertEqual(len(wrong_weekday("f", text)), 1)

