#la methode __str__ permet de definir comment l'objet sera affiche
#lorsqu'on utilise la fonction print sur l'objet

# Affichage des informations des voitures

class Voiture:
    def __init__(self, marque, vitesse, prix):
        self.marque = marque
        self.vitesse = vitesse
        self.prix = prix

    def __str__(self): #le __str__ permet de definir la representation de l'objet
        return f"Voiture: {self.marque}, Vitesse: {self.vitesse} km/h, Prix: {self.prix} €"
    
ferrari = Voiture("ferrari", 340, 250000)  # Création d'une instance de la classe Voiture
affichage = str(ferrari)  # Utilisation de la méthode __str__ pour obtenir la représentation de l'objet
print(affichage)  # Affiche les informations de la voiture

