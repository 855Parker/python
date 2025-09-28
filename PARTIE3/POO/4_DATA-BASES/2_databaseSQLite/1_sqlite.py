#ici on importe la baase de donnée sqlite3
import sqlite3

#ici on cree une variable dbase pour se connecter a la base de donnée  
dbase = sqlite3.connect("/home/dev/Documents/CODE/langages/PYTHON/BASES/PARTIE3/POO/4_DATA-BASES/2_databaseSQLite/database.db") #database.db est un fichier qu'on cree sur le disque pour stocker nos données







# important pour fermer notre connexion
dbase.close
