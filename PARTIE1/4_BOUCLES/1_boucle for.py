#Pourquoi utiliser une boucle ?
#Une boucle permet de répéter un bloc de code automatiquement, un certain nombre de fois ou jusqu'à ce qu'une condition soit remplie.


#La boucle for
#Utilisée pour parcourir une séquence (liste, chaîne, range, etc.)

#Syntaxe
#for variable in séquence:
    #bloc de code répété


#Exemple 1 : parcourir une liste

fruits = ['pomme','banane','orange']

for fruit in fruits:
    print(fruit)

#Explication
#ici on crée une varible fruit pour la sequence ou le tableaux de fruits et on l'éxécute




#range est une fonction intégrée de Python qui sert à générer une suite de nombres entiers.
#Elle est souvent utilisée avec une boucle for pour répéter une action un certain nombre de fois.

#Exemple 2 : utiliser range()

for x in range(5):
    print(x)  # de 0 à 4

# range(début, fin, pas)
for x in range(1, 10, 2):
    print(x)    # de 1 à 9, pas de 2
    
    
    
#Exemple 3 : afficher "bonjour" 100 fois
for i in range(100):
    print("bonjour")







