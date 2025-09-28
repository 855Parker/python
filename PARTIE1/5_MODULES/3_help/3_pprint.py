#la function pprint permet d'afficher des objets Python de manière lisible et structurée.
from pprint import pprint
import random
# Exemple d'utilisation de pprint pour afficher un dictionnaire
data = {
    'name': 'Alice',
    'age': 30,
    'city': 'Paris',
    'hobbies': ['reading', 'traveling', 'swimming'],
    'education': {
        'degree': 'Master',
        'field': 'Computer Science',
        'university': 'University of Paris'
    }
}
# Affichage du dictionnaire avec pprint
pprint(data)



# Exemple d'utilisation de pprint pour afficher une liste de dictionnaires
data_list = [
    {'name': 'Alice', 'age': 30, 'city': 'Paris'},
    {'name': 'Bob', 'age': 25, 'city': 'London'},
    {'name': 'Charlie', 'age': 35, 'city': 'New York'}
]
# Affichage de la liste de dictionnaires avec pprint
pprint(data_list)


# Exemple d'utilisation de pprint pour afficher un objet complexe
class Person:
    def __init__(self, name, age, city):
        self.name = name
        self.age = age
        self.city = city

    def __repr__(self):
        return f"Person(name={self.name}, age={self.age}, city={self.city})"
# Création d'une instance de la classe Person
person = Person('Alice', 30, 'Paris')
# Affichage de l'objet avec pprint
pprint(person.__dict__)  # Affiche les attributs de l'objet de manière structurée

