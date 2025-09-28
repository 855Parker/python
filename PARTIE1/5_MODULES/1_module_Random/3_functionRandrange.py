import random

# EXEMPLE 1

# x = random.randrange(100)  # Génère un nombre aléatoire aléatoire entre 0 et 100
# print(x)  # Affiche le nombre à virgule flottante aléatoire généré



# EXEMPLE 2
x = random.randrange(0, 100, 10)  # Génère un nombre aléatoire entre 0 et 100 avec un pas de 10
# Le troisième argument (10) spécifie le pas, donc les nombres générés seront 0, 10, 20, ..., 90.
print(x)  # Affiche le nombre à virgule flottante aléatoire généré