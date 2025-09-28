"""
on va essayer de mettre a jours les données qu'on a insérées dans la base de données sqlite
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

dico = {
    "prenom": "jojo",
    "nom": "dev",
    "salaire": 5000  # Ajout d'un nouveau champ pour l'exemple
}

"""
UPDATE est utilisé pour mettre à jour des données existantes
SET est utilisé pour spécifier les colonnes à mettre à jour (comme le salaire ici)
WHERE est utilisé pour filtrer les résultats (ici on va mettre à jour le salaire de l'employé dont le prénom est 'jojo' et le nom est 'dev')

"""

c.execute(""" UPDATE employees SET salaire = :salaire WHERE prenom = :prenom AND nom = :nom""", dico)


dbase.commit() 
dbase.close()