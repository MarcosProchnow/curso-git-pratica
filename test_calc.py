import unittest
from calc import soma

class Teste(unittest.TestCase):
    def test_soma(self):
        self.assertEqual(soma(2, 3), 5)
