import sqlite3

dbase = sqlite3.connect("/home/dev/Documents/CODE/langages/PYTHON/BASES/PARTIE3/POO/4_DATA-BASES/2_databaseSQLite/database.db") #database.db est un fichier qu'on cree sur le disque pour stocker nos données

"""
apres s'étre connecté a la base de on va creer un tableau pour y ajouter nos donnée 
et pour ca on va utiliser la methode cursor 
et c'est avec ce cursor qu'on va exécuter nos requete sql
"""
c = dbase.cursor()


c.execute("""
CREATE TABLE if not exists emplyées(
          prenom text,
          nom text
        )
""")

dbase.commit() # permet d'envoyer les requetes sql a la base de donnée

dbase.close


"""
if not exists permet de ne pas recréer le tableau si il existe deja
c.execute permet d'exécuter une requete sql
dbase.commit permet d'envoyer les requetes sql a la base de donnée
dbase.close permet de fermer la connexion a la base de donnée
"""