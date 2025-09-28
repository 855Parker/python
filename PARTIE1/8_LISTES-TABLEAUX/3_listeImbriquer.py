#liste imbriquée
# Une liste imbriquée est une liste qui contient d'autres listes comme éléments.

liste =[
    "langage",
    ["java","python"],
    ["javascript","php"["nodeJs"]],
    ["c","c++"],
]


print(liste[0])  # Affiche le premier élément de la liste principale
print(liste[1])  # Affiche le deuxième élément de la liste principale (qui est une sous-liste)
print(liste[1][0])  # Affiche le premier élément de la sous-liste à l'index 1 (qui est "java")
print(liste[2][0])  # Affiche le premier élément de la sous-liste à l'index 2 (qui est "javascript")
print(liste[2][1][0])  # Affiche le premier élément de la sous-liste à l'index 2, qui est "nodeJs"
print(liste[3][0])  # Affiche le premier élément de la sous-liste à l'index 3 (qui est "c")

# Affiche la liste imbriquée complète
print(liste[1])  # Affiche la sous-liste à l'index 1 (qui est ["java", "python"])
