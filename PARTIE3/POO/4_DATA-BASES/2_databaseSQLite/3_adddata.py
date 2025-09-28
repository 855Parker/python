"""
ici nous allons voir comment ajouter des données dans une base de donnée sqlite
"""
import sqlite3

dbase = sqlite3.connect("/home/dev/Documents/CODE/langages/PYTHON/BASES/PARTIE3/POO/4_DATA-BASES/2_databaseSQLite/database.db") #database.db est un fichier qu'on cree sur le disque pour stocker nos données


c = dbase.cursor()


c.execute("""
CREATE TABLE if not exists employees(
          prenom text,
          nom text,
          salaire int
        )
""")

"""
ici on va ajouter des données dans notre tableau employées
on va utiliser la méthode execute pour exécuter une requete sql d'insertion
NB: le "INSERT INTO employées VALUES" est obligatoire pour ajouter des données
"""
dico = {
    "prenom": "jojo",
    "nom": "dev",
    "salaire": 3000  # Ajout d'un nouveau champ pour l'exemple
}
c.execute("INSERT INTO employees VALUES (:prenom, :nom, :salaire)", dico)

dbase.commit() 
dbase.close()


"""
pour lancer la database, on tape crtl + shift + p
ensuite on tape sqlite:open database.db
et on choisit le fichier database.db
on peut alors voir les données qu'on a insérées


"""