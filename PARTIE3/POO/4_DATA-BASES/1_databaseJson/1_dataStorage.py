import json


#on creer une variable fichier pour stocker le nom du fichier
fichier = "settings.json"

#maintenant on ouvre le fichier en "r" pour lire son contenu en tant que f (as f) qui est une variable
with open(fichier, "r") as f:
    settings = json.load(f) #on charge le contenu du fichier JSON dans la variable settings 

print(settings.get("fontSize")) #on affiche le contenu de la variable settings

"""
en gros on peut creer une base de donnée avec un fichier json pour stocker des donnée,
on peut la modifier y ajouter des donner et en supprimer,
pour plus de détail aller à la PARTIE2 dans le dossier FICHIER

"""