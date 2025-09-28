#Boucles imbriquées (boucles dans des boucles)

#Exemple

for i in range(3):
    for x in range(2):
        print(f"i={i}, x={x}")


 #Explication :
#La boucle extérieure tourne 3 fois (i = 0, 1, 2)

#Pour chaque i, la boucle intérieure tourne 2 fois (j = 0, 1)






#✅ Exemple 2 : Afficher un carré d’étoiles ⭐

for ligne in range(3):
    for colonne in range(5):
        print('*', end='')
    print()

 #Explication :
#Il y a 3 lignes

#Chaque ligne contient 5 étoiles

#end="" empêche le retour à la ligne

#print() à la fin saute à la ligne suivante

