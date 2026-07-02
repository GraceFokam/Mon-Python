from abc import abstractmethod
import math


class Couleur:
    def __init__(self, nom, code):
        self.nom = nom
        self.code = code
    def afficher_Details(self):
        print(f"couleur: {self.nom} ({self.code}).")


class Figure:
    def __init__(self, couleur, nom):
        self.nom = nom
        self.couleur = couleur
        
    def afficher_Details(self):
        print(f"Figure  {self.nom}.")
        ({self.couleur})

    @abstractmethod
    def calculer_aire(self):
        pass
    
    @abstractmethod
    def calcul_perimetre(self):
        pass


class Cercle(Figure):

    def __init__(self, couleur, rayon):
        self.rayon = rayon
        super().__init__(couleur)

    def calculer_aire(self):
        return math.pi * (self.rayon**2)
    
    def calculer_perimetre(self):
        return 2 * math.pi * self.rayon
    
    

class Rectangle(Figure):

    def __init__(self, couleur, longueur, largeur):
        super().__init__(couleur)
        self.longueur = longueur
        self.largeur = largeur

    def calculer_aire(self):
        return self.longueur * self.largeur

    def calculer_perimetre(self):
        return 2 * (self.longueur + self.largeur)
    

class triangle(Figure):

    def __init__(self, couleur, base, hauteur):
        super().__init__(couleur)
        self.base = base
        self.hauteur = hauteur

    def calculer_aire(self):
        return (self.base * self.hauteur)/2

    def calculer_perimetre(self):
        return 

