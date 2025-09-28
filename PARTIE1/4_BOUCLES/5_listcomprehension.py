#comprehension de liste
# La compréhension de liste est une manière concise de créer des listes en Python.
# Elle permet de générer une nouvelle liste en appliquant une expression à chaque élément d'une séquence (comme une liste ou un range).
# C'est une alternative plus lisible et souvent plus performante que les boucles traditionnelles.

#exemple de liste:

liste = [-5, -4, -3, -2, -1, 0, 1, 2, 3, 4, 5]
nombre = [] #permet de stocker les nombres positifs
for x in liste:
    if x > 0:
        nombre.append(x) 
print(nombre)


#exemple de comprehension de liste:

liste = [-5, -4, -3, -2, -1, 0, 1, 2, 3, 4, 5]
nombre = [x for x in liste if x > 0]  # Crée une nouvelle liste avec les nombres positifs
print(nombre)


#autre exemple de conprehension de liste:
nombres = [x for x in range(10)]  # Crée une liste de nombres de 0 à 9
print(nombres)  # Affiche: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

# Exemple de compréhension de liste pour créer une liste des carrés des nombres
nombres_carres = [x**2 for x in nombres]  # Crée une liste des carrés des nombres
print(nombres_carres)  # Affiche: [0, 1, 4, 9, 16, 25, 36, 49, 64, 81]

