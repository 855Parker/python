#init permet d'initialiser les instances de la classe
# On peut y definir des attributs et des methodes qui seront propres a chaque instance

"""
self permet d’accéder et de modifier les données (attributs et méthodes)
 de l’objet courant à l’intérieur de la classe.
"""

"""
class Chien:
    def __init__(self, nom, age):
        self.nom = "rex"      # Attribut nom de l'instance
        self.age = 5      # Attribut age de l'instance

    def aboyer(self):
        print(f"{self.nom} aboie !")

# Création d'une instance
mon_chien = Chien("Rex", 5)
print(mon_chien.nom)  # Affiche "Rex"
print(mon_chien.age)  # Affiche 5
mon_chien.aboyer()    # Affiche "Rex aboie !"
"""

#EXEMPLE

class Voiture:
    def __init__(self,marque, modele, annee):
        self.marque = marque
        self.modele = modele
        self.annee = annee  
    def afficher_details(self):
        print(f"Voiture: {self.marque} {self.modele}, Année: {self.annee}") 
# Création d'une instance de la classe Voiture
ma_voiture = Voiture("Toyota", "Corolla", 2020)
# Affichage des détails de la voiture
ma_voiture.afficher_details()  # Affiche "Voiture: Toyota Corolla, Année: 2020"
# Accès aux attributs de l'instance
print(ma_voiture.marque)  # Affiche "Toyota"
print(ma_voiture.modele)  # Affiche "Corolla"
print(ma_voiture.annee)   # Affiche 2020


