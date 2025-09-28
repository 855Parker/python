# Conditions combinées
#Utilise les opérateurs logiques :

#and → les deux conditions doivent être vraies
#or → au moins une condition doit être vraie
#not → inverse la condition

#EXEMPLE (and)

age = 20
nationalite = "togolaise"

if age >= 18 and nationalite == "togolaise":
    print('femme majeur et peux voter au togo')


#EXEMPLE (or)

age = 17
permis = "true"

if age >= 18 or permis:
    print('tu peux conduire accompagné')
else:
    print('tu peux pas conduire')


#Explication :
#age >= 18 est False

#permis est True
#✅ Comme au moins une est vraie, l’ensemble est True, donc le message "Tu peux conduire accompagné" s’affiche.



#EXEMPLE (not)

connecte = False

if not connecte:
    print('veuillez vous connecter')
else:
    print('Bienvenue')

#Explication :
#connecte est False

#not connecte devient donc True
#✅ Le message "Veuillez vous connecter" s’affiche.







