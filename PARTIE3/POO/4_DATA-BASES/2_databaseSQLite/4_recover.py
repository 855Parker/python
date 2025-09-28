'''
on va recuperer les données qu'on a insérées dans la base de données sqlite
'''

import sqlite3

dbase = sqlite3.connect("/home/dev/Documents/CODE/langages/PYTHON/BASES/PARTIE3/POO/4_DATA-BASES/2_databaseSQLite/database.db") #database.db est un fichier qu'on cree sur le disque pour stocker nos données


c = dbase.cursor()

c.execute("""
CREATE TABLE if not exists employees(
          prenom text,
          nom text
        )
""")


"""
SELECT est utilisé pour récupérer des données
* signifie qu'on veut récupérer toutes les elements de la table employees
WHERE est utilisé pour filtrer les résultats (ici on va récupérer les employés dont le prénom est 'ryan')
c.fetchall() permet de récupérer toutes les lignes qui correspondent à la requête (en gros indispensable pour afficher les résultats)
"""

c.execute("SELECT * FROM employees")
#c.execute("SELECT * FROM employees WHERE prenom = 'ryan'")
data = c.fetchall()
print(data)


dbase.commit() 
dbase.close()