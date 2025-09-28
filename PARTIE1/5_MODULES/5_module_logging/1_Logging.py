import logging

"""
le module logging est utilisé pour enregistrer des messages de log dans une application.

Il permet de suivre l'exécution du programme, de déboguer et de conserver un historique
des événements importants.

Il est souvent utilisé pour remplacer les instructions print dans les applications plus complexes.

Il offre différents niveaux de gravité pour les messages, tels que DEBUG, INFO, WARNING,
ERROR et CRITICAL, permettant de filtrer les messages en fonction de leur importance.

Il peut également être configuré pour enregistrer les messages dans des fichiers, envoyer des e-mails
ou les afficher dans la console.

Il est recommandé d'utiliser le module logging plutôt que des instructions print pour les applications
plus complexes, car il offre plus de flexibilité et de contrôle sur la gestion des messages delog.
"""



#les 5 type de message qu'on peut aficher en fonction du niveau de gravité
logging.debug("Ceci est un message de débogage")
logging.info("Ceci est un message d'information")
logging.warning("Ceci est un message d'avertissement")
logging.error("Ceci est un message d'erreur")
logging.critical("Ceci est un message critique")

