import unittest
from check import count_line, facts, affected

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
