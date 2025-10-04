from typing import List, Iterator, Optional

# Classe de base : Personne
class Personne:
    # Constructeur
    def __init__(self, nom: str, age: int):
        self.nom = nom
        self.age = age

    # Méthode pour afficher l'objet sous forme lisible
    def __str__(self):
        return f"{self.nom} ({self.age} ans)"

# Classe dérivée : Étudiant
class Etudiant(Personne):
    # Constructeur
    def __init__(self, nom: str, age: int, programme: str):
        super().__init__(nom, age)
        self.programme = programme

    # Méthode pour afficher l'objet étudiant
    def __str__(self):
        return f"Étudiant: {self.nom}, {self.age} ans, programme: {self.programme}"

# Classe dérivée : Professeur
class Professeur(Personne):
    # Constructeur
    def __init__(self, nom: str, age: int, matiere: str):
        super().__init__(nom, age)
        self.matiere = matiere

    # Méthode pour afficher l'objet professeur
    def __str__(self):
        return f"Professeur: {self.nom}, {self.age} ans, matière: {self.matiere}"

# Itérateur personnalisé pour la pile
class PileIterator(Iterator):
    # Constructeur
    def __init__(self, elements: List[Personne]):
        self._elements = elements
        self._index = len(elements)

    # Retourne le prochain élément lors de l'itération
    def __next__(self) -> Personne:
        if self._index == 0:
            raise StopIteration
        self._index -= 1
        return self._elements[self._index]

# Collection : pile
class Pile:
    # Constructeur
    def __init__(self):
        self._elements: List[Personne] = []

    # Ajoute un élément au sommet de la pile
    def empiler(self, personne: Personne):
        self._elements.append(personne)

    # Retourne un itérateur pour parcourir la pile
    def __iter__(self):
        return PileIterator(self._elements)

# Exemple d’utilisation
if __name__ == "__main__":
    pile = Pile()  # Création d'une pile vide

    # Ajout d'étudiants et professeurs à la pile
    pile.empiler(Etudiant("Alice", 19, "Programmation"))
    pile.empiler(Etudiant("Marc", 20, "Cybersécurité"))
    pile.empiler(Professeur("Mme Dubé", 45, "POO"))
    pile.empiler(Professeur("M. Tremblay", 50, "Base de données"))

    # Parcours de la pile du haut vers le bas
    print("Parcours de la pile (haut vers bas) :")
    for personne in pile:
        print(" -", personne)
