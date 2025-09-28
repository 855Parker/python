import os

#chemin = "/CODE/PYTHON/COURS/5_MODULES/2_module_OS/DossierExemple"
#dossier = os.path.join(chemin, "NouveauDossier") # Crée un nouveau dossier dans le chemin spécifié
# la function join() permet de combiner des chemins de manière sécurisée, en utilisant le séparateur de chemin approprié pour le système d'exploitation.
#os.makedirs(dossier, exist_ok=True)  # Crée le dossier, ignore l'erreur si le dossier existe déjà
# os.makedirs() crée tous les répertoires intermédiaires nécessaires pour atteindre le chemin spécifié.
# exist_ok=True permet de ne pas lever d'exception si le dossier existe déjà.

#print(f"Dossier créé : {dossier}")  #le f-string(f) permet d'insérer des variables dans une chaîne de caractères de manière lisible.



# exemple 

# chemin = "/CODE/PYTHON/COURS/5_MODULES/2_module_OS/DossierExemple"
# dossier = os.path.join(chemin, "NouveauDossier2")  # Crée un nouveau dossier dans le chemin spécifié
# os.makedirs(dossier)
# print(dossier)


chemin = "/CODE/PYTHON/COURS/5_MODULES/2_module_OS/DossierExemple"
dossier = os.path.join(chemin, "NouveauDossier4")  # Crée un nouveau dossier dans le chemin spécifié
os.makedirs(dossier)
print(dossier)