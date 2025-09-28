"""
on va voir comment supprimer des données dans une base de données sqlite
"""

import sqlite3

dbase = sqlite3.connect("/home/dev/Documents/CODE/langages/PYTHON/BASES/PARTIE3/POO/4_DATA-BASES/2_databaseSQLite/database.db") #database.db est un fichier qu'on cree sur le disque pour stocker nos données

c = dbase.cursor()

c.execute("""
CREATE TABLE if not exists employees(
          prenom text,
          nom text,
          
        )
""")

dico = {
    "prenom": "jojo",
    "nom": "dev",
    "salaire": 5000  
}

c.execute("DELETE FROM employees WHERE prenom = :prenom AND nom = :nom", dico)
#c.execute("DELETE FROM employees") #permet de supprimer toutes les données de la table employees


dbase.commit() 
dbase.close()