import unittest
from engine import Game

class T(unittest.TestCase):
    def test_dark_cave_needs_lamp(self):
        g = Game(); g.do("go north")
        self.assertIn("too dark", g.do("go east"))
    def test_full_win(self):
        g = Game()
        for cmd in ["take lamp", "go north", "take key", "go east"]:
            g.do(cmd)
        g0 = Game(); g0.do("take lamp"); g0.do("go north"); g0.do("go east")
        self.assertIn("locked", g0.do("open chest"))
        self.assertIn("win", g.do("open chest"))
        self.assertTrue(g.won)
    def test_bad_input(self):
        g = Game()
        self.assertEqual(g.do("dance"), "I don't understand.")
        self.assertEqual(g.do("take sword"), "Nothing like that here.")
if __name__ == "__main__": unittest.main()
