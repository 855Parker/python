#l'heritage permet de creer une nouvelle classe a partir d'une classe existante
#la nouvelle classe herite des attributs et methodes de la classe existante
#la classe existante est la classe mere et la nouvelle classe est la classe fille

projets = ["pr_GOT", "pr_avengers","Breaking Bad", "Harry Potter"]

class Utilisateur:
    def __init__(self, nom, prenom):
        self.nom = nom
        self.prenom = prenom

    def __str__(self):
        return f"Utilisateur: {self.prenom} {self.nom}"
    
    def afficher_projets(self):
        for projet in projets:
            print(projet)

class UtilisateurPremium(Utilisateur): # UtilisateurPremium hérite de la classe Utilisateur
    # Ici, on peut ajouter des attributs ou des méthodes spécifiques à UtilisateurPremium
    def __init__(self, nom, prenom):
        Utilisateur.__init__(self, nom, prenom)


ryan = UtilisateurPremium("Ryan", "wells")
ryan.afficher_projets()     # Affiche les projets de l'utilisateur
