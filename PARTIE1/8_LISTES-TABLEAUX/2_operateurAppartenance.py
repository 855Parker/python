# les opérateurs d'appartenance permettent de vérifier si un élément est présent dans une liste ou non.
utilisateurs = [
    "jean",
    "paul",
    "marie",
    "sophie",
    "lucie",
]
# Vérification de l'appartenance d'un élément
if "paul" in utilisateurs:
    print("Paul est dans la liste des utilisateurs.")
  
  
  
    
#exemple d'utilisation de remove
#cette methode nous permet de verifier si un élément est dans la liste avant de le supprimer
utilisateurs = [
    "jean",
    "paul",
    "marie",
    "sophie",
    "lucie",
]
if "paul" in utilisateurs:
    utilisateurs.remove("paul")  # Supprime "paul" de la liste
    print("Paul a été supprimé de la liste des utilisateurs.")



#exemple d'utilisation 
# ici on va fair la vérification d'une chaine de caractère

langue = "java" in ["python", "java", "c++", "javascript"]
if langue:
    print("La langue est présente dans la liste.")
    




#exemple d'utilisation

langue = "java" in "javascript"
if langue:
    print("La langue est présente dans la chaîne de caractères.")
    
    

