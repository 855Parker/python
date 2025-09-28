#les methodes statiques sont des methodes qui ne prennent pas d'instance
#comme parametre, elles sont liees a la classe et non a l'instance
#elles sont utiles pour des operations qui ne necessitent pas d'acceder aux attributs
#ou methodes de l'instance


class Voiture:
    def __init__(self, marque, vitesse, prix):
        self.marque = marque
        self.vitesse = vitesse
        self.prix = prix

    @staticmethod
    def afficher_info_voiture(marque, vitesse, prix):
        return f"Voiture: {marque}, Vitesse: {vitesse} km/h, Prix: {prix} €"
    print(afficher_info_voiture("lamborghini", 350, 200000))  # Affiche les informations de la voiture

    
