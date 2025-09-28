#la methode join permet de fusionner les éléments d'une liste en une seule chaîne de caractères, en utilisant un séparateur spécifié.

liste = [
    "python",
    "javascript",
    "dart(flutter)",
    "sont",
    "mes",
    "langages",
    "de",
    "programmation"
]

resultat = " ".join(liste)  # Fusionne les éléments de la liste avec un espace comme séparateur

#resultat = "_".join(liste)  # Fusionne les éléments de la liste avec un underscore comme séparateur
# resultat = ", ".join(liste)  # Fusionne les éléments de la liste avec une virgule et un espace comme séparateur
# resultat = " - ".join(liste)  # Fusionne les éléments de la liste avec un tiret comme séparateur
# resultat = "".join(liste)  # Fusionne les éléments de la liste sans séparateur
# resultat = " | ".join(liste)  # Fusionne les éléments de la liste avec un pipe comme séparateur
# resultat = "\n".join(liste)  # Fusionne les éléments de la liste avec un saut de ligne comme séparateur
print("Liste fusionnée :", resultat)  # Affiche la chaîne de caractères résultante