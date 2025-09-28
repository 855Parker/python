# la methode f-string permet de formater des chaînes de caractères en insérant des variables directement dans la chaîne.
# en gros c'est une autre  methode de concaténation

protocole = "https://"
nom_du_site = "docstring"
extension = "fr"

print(f"{protocole}www.{nom_du_site}.{extension}")