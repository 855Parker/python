import os

chemin = "/CODE/PYTHON/COURS/5_MODULES/2_module_OS/DossierExemple"
dossier = os.path.join(chemin, "NouveauDossier4")  # Chemin du dossier à supprimer
os.removedirs(dossier) # Supprime le dossier et tous les sous-dossiers 
# Si le dossier n'est pas vide, une exception sera levée.
print(f"Dossier supprimé : {dossier}")  # Affiche le chemin du dossier supprimé dans le terminal

# Note: Si vous souhaitez supprimer un dossier qui n'est pas vide, vous pouvez utiliser shutil.rmtree(dossier) à la place.
# Cela supprimera le dossier et tout son contenu de manière récursive.
# Assurez-vous de faire attention lors de la suppression de dossiers, car cette action est irréversible.