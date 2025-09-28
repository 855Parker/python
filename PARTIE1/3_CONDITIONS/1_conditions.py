# 1. Qu’est-ce qu’une condition ?
# Une condition permet d’exécuter un bloc de code seulement si une expression est vraie (True)


#Le mot-clé if

#syntaxe
#if condition:
    # bloc de code si condition est vrai

#EXEMPLE
#age = 20
#if age >= 18:
#    print('tu es majeur')
#✅ Le code est indenté (décalé à droite) avec 4 espaces ou une tabulation.



#Le mot-clé else

#syntaxe
#if condition:
    #si condition vraie
#else:
    #si condition est fausse


#EXEMPLE

age = 20

if age >= 18:
    print('vous êtes majeur')
else:
    print('vous êtes mineurs')




#Le mot-clé elif (else if)

#syntaxe:
#if condition1:
    #si condition vraie
#elif condition2:
    #si condition2 vraie
#else:
    #si aucune condition n'est vraie



#EXEMPLE
#note = 18

#if note >= 18:
#    print('tu as la moyenne')
#elif note >= 10:
#    print('tu as une moyenne passable')
#else:
#    print("tu n'as pas la moyenne")


# EXEMPLE

# age = ""
# age = int(input ("Please enter your age: "))
# if age >= 18:
#     print("You are an adult.")
# elif age >= 13:
#     print("You are a teenager.")
# else :
#     print("You are a child.")

# eXEMPLES

utilisateur = ""
utilisateur = input("Please enter your username: ")
if utilisateur == "admin":
    print("Welcome, admin!")
elif utilisateur == "root":
    print("Welcome, root user!")
else:
    print("access denied, you are not an admin or root user.")
    
    
    # EXEMPLE AVEC OPERATEUR LOGIQUE
    
    note = 21
if note < 10:
    print("tu n'as pas la moyenne")
elif note >= 10 and note < 15:
    print("tu as une moyenne passable")
elif note >= 15 and note < 18:
    print("tu as une bonne moyenne")
elif note >= 18:
    print("tu as une excellente moyenne")
else:
    print("excellent travail, continue comme ça !")
    
    





