#les methodes de classe permettent de definir des comportements predefinis pour eviter de
#repetre le meme code a chaque fois que l'on cree une instance de la classe
#l'instance nous permet de creer un objet a partir d'une classe.

class Voiture:
    def __init__(self,marque, vitesse, prix):
        self.marque = marque
        self.vitesse = vitesse
        self.prix = prix

#ici on va définir la methode
@classmethod
def lamborghini(cls): #(cls) veut dire class donc permet d'acceder aux attributs de la classe
    return cls(marque="lamborghini", vitesse=350, prix=200.000)

@classmethod
def ferrari(cls):
    return cls(marque="ferrari", vitesse=340, prix=250.000)

# Création d'une instance de la classe Voiture
lambo = Voiture.lamborghini()  # Utilisation de la méthode de classe
ferrari = Voiture.ferrari()  # Utilisation de la méthode de classe