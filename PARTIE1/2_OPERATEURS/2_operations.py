# 1. Opérations arithmétiques
# Ce sont les opérations de base en mathématiques :

# Opérateur	             Description	              Exemple (a = 10, b = 3)	             Résultat
# +	                      Addition	                  a + b	                                 13
# -	                      Soustraction	              a - b	                                 7
# *	                      Multiplication	          a * b	                                 30
# /	                      Division flottante	      a / b	                                 3.333...
# //	                  Division entière	          a // b	                             3
# %	                      Modulo	                  a % b	                                 1
# **	                  Exponentiation	          a ** b	                             1000


# Exemple :
# a = 10
# b = 3
# print(a + b)  # 13
# print(a / b)  # 3.333...
# print(a ** b) # 1000




                 ##################################################

# 2. Opérations d'affectation
# Elles permettent de modifier une variable directement :

# Opérateur	                    Équivalent	                  Signification
# =	                             x = y	                      affectation
# +=	                         x = x + y	                  addition
# -=	                         x = x - y	                  soustraction
# *=	                         x = x * y	                  multiplication
# /=	                         x = x / y	                  division
# //=	                         x = x // y	                  division entière
# %=	                         x = x % y	                  modulo
# **=	                         x = x ** y	                  puissance



# Exemple :
# x = 5

# x += 3   # x = 8
# x *= 2   # x = 16



                     ##################################################

# 3. Opérations de comparaison
# Elles retournent True ou False (booléens) :


# Opérateur	                    Signification	            Exemple (a = 5, b = 10)
# ==	                        Égal à	                     a == b → False
# !=	                        Différent de	             a != b → True
# <	                            Inférieur à	                 a < b → True
# >	                            Supérieur à	                 a > b → False
# <=	                        Inférieur ou égal	         a <= b → True
# >=	                        Supérieur ou égal	         a >= b → False



                    ###############################################

# 4. Opérations logiques
# Utilisées pour combiner plusieurs conditions :

# Opérateur               	Signification	                       Exemple
# and	                        et	                                a > 2 and a < 10 → True
# or	                        ou	                                a < 2 or a > 10 → False
# not	                       pas / négation	                    not (a == b) → True




                    #############################################

# 5. Opérations sur les chaînes de caractères

# nom = "Jean"
# prenom = "Pierre"
#
# # Concaténation
# nom_complet = prenom + " " + nom  # "Pierre Jean"
#
# # Répétition
# rire = "ha" * 3   # "hahaha"


                 ###############################################

# 6. Opérations sur les listes


# nombres = [1, 2, 3]
#
# # Concaténation
# autres = [4, 5]
# tout = nombres + autres  # [1, 2, 3, 4, 5]
#
# # Répétition
# triple = nombres * 3  # [1, 2, 3, 1, 2, 3, 1, 2, 3]





                  ############################################

# 7. Priorité des opérations
# Comme en mathématiques, Python suit l'ordre de priorité :

# () parenthèses

# ** puissance

# *, /, //, %

# +, -


# Exemple :

# x = 2 + 3 * 4    # 14
# y = (2 + 3) * 4  # 20




               ##################################################


#  Exercices pratiques
# 🔸 Exercice 1 :
# Crée deux variables a = 20 et b = 6. Affiche :
#
# leur somme
#
# leur différence
#
# le reste de leur division
#
# leur puissance
#
# 🔸 Exercice 2 :
# Crée une variable texte = "Python". Affiche le mot répété 5 fois avec un espace entre chaque.
#
# 🔸 Exercice 3 :
# Teste si un nombre x = 15 est compris entre 10 et 20 (inclus) à l’aide d’une opération logique.


               #########################################


# À retenir
# Python permet des opérations sur nombres, chaînes, listes, booléens.
#
# Tu peux chaîner des opérations avec les opérateurs and, or, not.
#
# L'ordre des opérations est essentiel pour obtenir le bon résultat.
#
# Utilise type() pour vérifier le type avant une opération.