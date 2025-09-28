class Voiture:
    marque = "Renault"

voiture_1 = Voiture()
voiture_2 = Voiture()


#maintenant on va modifier la marque de l'instance voiture_1

voiture_1.marque = "Peugeot"

print(voiture_1.marque,voiture_2.marque )  # Affiche "Peugeot" pour voiture_1 et "Renault" pour voiture_2

