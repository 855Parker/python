#L'instruction pass
#Si tu veux laisser vide un bloc if, tu peux écrire pass :


# À quoi sert pass ?
#pass est une instruction vide. Elle est utilisée quand tu dois écrire une condition, une fonction ou une boucle… mais que tu ne veux rien faire pour l’instant (comme un bloc temporairement vide).


#✅ Exemple avec une condition if
age = 17

if age >= 18:
    print('majeur')
else:
    pass   # On ne fait rien si l'âge est < 18 (peut-être à compléter plus tard)


#Explication :
#Si age est inférieur à 18, le bloc else est exécuté.
#Ici, pass fait que Python ne fait rien, mais n'affiche pas d'erreur.



#✅ Exemple dans une fonction vide

def a_faire():
    pass   # Fonction vide, prévue pour plus tard

a_faire()




#✅ Exemple dans une boucle vide

for x in range(5):
    pass   # Pour chaque x, on ne fait rien (peut être rempli plus tard)




#Pourquoi utiliser pass ?

#Pour éviter une erreur de syntaxe quand un bloc est requis mais que tu n’as encore rien à y mettre.
#Pour réserver une structure que tu complèteras plus tard.