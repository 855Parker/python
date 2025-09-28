#Imbrication de conditions
#Tu peux mettre une condition dans une autre :

age = 20
sexe = "femme"

if age >= 18:
    if sexe == "femme":
        print("Femme majeure")
    else:
        print("Homme majeur")
else:
    print("Mineur(e)")


 #Explication :
#On vérifie d’abord si age >= 18

#Si c’est vrai, on entre dans le bloc du if

#Ensuite, on vérifie le sexe

#Sinon, si age < 18, on affiche directement "Mineur(e)"
