
# 1. Qu’est-ce qu’une variable en Python ?
# Une variable est un nom que l'on donne à une donnée pour pouvoir la réutiliser.

# nom = 'Alice';
# age = 25;
#
# print(nom,age);

# Ici, nom est une variable contenant une chaîne de caractères, et age contient un entier.



                   ##############################################
# 2. Les règles de nommage
# Commence par une lettre ou un underscore _
# Ne contient pas d’espace
# Ne contient que des lettres, chiffres, ou underscores
# Sensible à la casse (Nom ≠ nom)


 # Exemples valides :

# nom_utilisateur = "Bob";
# _age = 30;


# Exemples invalides :
#  1nom = "Alice";           # Commence par un chiffre
#  nom utilisateur = "Bob"   # Contient un espace


                         #######################################


# 3. Types de données
# Python détecte automatiquement le type de la donnée affectée à une variable :


# Type	                       Exemple
#
# int	                       x = 5
# float	                       y = 3.14
# str	                       nom = "Eve"
# bool	                       actif = True
# list	                       nombres = [1, 2, 3]
# dict	                       personne = {"nom": "Alice", "age": 25}
# NoneType	                   x = None



                       ###########################################


# 4.Affectation de variables

# Simple :
# a = 10
# b = "Hello"


# Multiple :
# x, y = 5, 10
# nom, age = "Alice", 30 


# Même valeur :
# a = b = c = 100



                      ##############################################

# 5. Réaffectation

# On peut changer la valeur (et même le type) d’une variable à tout moment :
# x = 10      # int
# x = "Texte" # str


                   ###############################################


# 6. Opérations sur variables

# a = 10
# b = 5

# print(a + b)  # Addition
# print(a - b)  # Soustraction
# print(a * b)  # Multiplication
# print(a / b)  # Division



                   ##############################################

# 7. La fonction type() et id()

# x = 42
# print(type(x))  # <class 'int'>
# print(id(x))    # identifiant mémoire de la variable





                ################################################



# 8. Variables globales vs locales

# x = "global"
#
# def ma_fonction():
#     x = "locale"
#     print(x)
#
# ma_fonction()   # Affiche "locale"
# print(x)        # Affiche "global"



            ###################################################


# 9. Exercices pratiques

# 🔹 Exercice 1
# Déclare une variable nom contenant ton prénom, et une variable age avec ton âge, puis affiche un message comme :
# Bonjour, je m'appelle Alice et j'ai 25 ans.


# 🔹 Exercice 2
# Crée deux variables a et b, puis affiche la somme, la différence, le produit et le quotient.


# 🔹 Exercice 3
# Crée une variable x avec une valeur entière. Modifie-la ensuite pour qu’elle devienne un float, puis une chaîne de caractères. Affiche son type à chaque étape.




                ###############################################################


#  10. À retenir
# Les variables sont dynamiques en Python (pas besoin de déclarer le type).
#
# Tu peux réaffecter des valeurs à tout moment.
#
# Utilise type() pour vérifier le type.
#
# Respecte les règles de nommage !





