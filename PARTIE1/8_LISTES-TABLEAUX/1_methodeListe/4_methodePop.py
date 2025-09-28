#la methode pop permet d'éléver des élément d'une liste grace a son index

employes = [
    "carlos",
    "jean",
    "marie",
    "paul",
    "sophie",
    "lucie",
    "antoine"
]

#ici on supprime la 2eme élément de la liste (marie) et on le stocke dans une variable element_supprime
element_supprime = employes.pop(2)  # Supprime l'élément à l'index 2 (marie)
print("Élément supprimé :", employes)
