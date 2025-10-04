import unittest
from iterator_example import Pile, Etudiant, Professeur

class TestIteratorPattern(unittest.TestCase):
    def test_lifo_order(self):
        pile = Pile()
        pile.empiler(Etudiant("Alice", 19, "Programmation"))
        pile.empiler(Professeur("M. Tremblay", 50, "Base de données"))

        result = [str(p) for p in pile]
        self.assertIn("Professeur: M. Tremblay", result[0])
        self.assertIn("Alice", result[-1])

if __name__ == "__main__":
    unittest.main()
