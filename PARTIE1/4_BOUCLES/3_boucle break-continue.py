#Mots-clés utiles : break et continue

#break : sort de la boucle immédiatement
for x in range(10):
    if x == 5:
        break
    print(x)



# continue : passe à l’itération suivante

for x in range(10):
    if x == 5:
        continue
    print(x)


#Exemple: continue

#la function isdigit() vérifie si une chaîne de caractères ne contient que des chiffres.

liste = ['pomme', 'banane', 'orange', 'kiwi']
for fruit in liste:
    if fruit.isdigit() :
        continue  # passe à l'itération suivante
    print(fruit)
    

#exemple: break

iste = ['pomme', 'banane', 'orange', 'kiwi']
for fruit in liste:
    if fruit == 'banane':
        break  #sortir de la boucle
    print(fruit)
    
#exemple complet de continue et break
liste = ['pomme', 'banane', 'orange', 'kiwi']
for fruit in liste:
    if fruit == 'banane':
        print("On a trouvé une banane, on sort de la boucle")
        break  #sortir de la boucle
    elif fruit.isdigit():
        print("On a trouvé un chiffre, on passe à l'itération suivante")
        continue  # passe à l'itération suivante
    print(fruit)

#isdigit() vérifie si une chaîne de caractères ne contient que des chiffres.
#itération signifie une répétition d'une boucle.
#continue permet de sauter l'itération en cours et de passer à la suivante.
