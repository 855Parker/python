import logging

# Configuration de base du logging
"""
la configurtaion de base du module logging permet de définir le niveau de gravité des messages
et le format dans lequel ils seront affichés ou enregistrés.
"""

"""
format='%(asctime)s : permet d'afficher l'heure à laquelle le message a été enregistré,
%(levelname)s       : permet d'afficher le niveau de gravité du message (DEBUG, INFO, WARNING, ERROR, CRITICAL),
%(message)s        : permet d'afficher le message lui-même .    
"""

logging.basicConfig(level=logging.CRITICAL, format='%(asctime)s - %(levelname)s - %(message)s')


logging.debug("Ceci est un message de débogage")
logging.info("Ceci est un message d'information")
logging.warning("Ceci est un message d'avertissement")
logging.error("Ceci est un message d'erreur")
logging.critical("Ceci est un message critique")