import logging 

logging.basicConfig(level=logging.DEBUG, 
                    filename='/home/dev/Documents/CODE/langages/PYTHON/BASES/PARTIE1/5_MODULES/5_module_logging/3_pratiqLogging/app.log', # Spécifie le fichier où les logs seront enregistrés(tjrs mettre le chemin complet si nécessaire)
                    filemode='w',  # 'w' pour (écrire) écraser le fichier, 'a' pour ajouter
                    format='%(asctime)s - %(levelname)s - %(message)s') 

logging.debug("Ceci est un message de débogage")
logging.info("Ceci est un message d'information")
logging.warning("Ceci est un message d'avertissement")
logging.error("Ceci est un message d'erreur")
logging.critical("Ceci est un message critique")
