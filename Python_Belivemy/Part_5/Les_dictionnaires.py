liste = [
    "Barack",
    "Obama",
    50,
    "Président des Etats-Unis",
    "Hamburger"
]

dictionnaire = {
    "prenom": "Barack",
    "adresse": {
        "rue": "rue",
        "pays": "Etats-Unis",
        "domicile": "maison"
    },
    "nom": "Obama",
    "age": 50,
    "metier": "Président des Etats-Unis",
    "plat_prefere": "Hamburger"
}

print(f"{liste[0]} {liste[1]} ({liste[2]} ans) - {liste[3]} : "
      f"il adore manger ce plat \"{liste[4]}\"")

print(f"{dictionnaire['prenom']} {dictionnaire['nom']} "
      f"({dictionnaire['age']} ans) - {dictionnaire['metier']} : "
      f"il adore manger ce plat \"{dictionnaire['plat_prefere']}\". "
      f"{dictionnaire['adresse']['pays']}")

# .get() renvoie None si la clé n'existe pas (au lieu d'une KeyError)
print(dictionnaire.get("pseudo"))

# vider un dictionnaire (= {} crée un nouveau dico, .clear() vide l'existant)
dictionnaire = {}

# il est tout à fait possible d'imbriquer les listes et les dictionnaires

utilisateurs = [
    {
        "prenom": "Barack",
        "nom": "Obama",
        "age": 50
    },
    {
        "prenom": "Elon",
        "nom": "Musk",
        "age": 50
    }
]

print(utilisateurs[0]["prenom"])
