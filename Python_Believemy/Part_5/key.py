president = {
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

# modifier une valeur (ou ajouter la clé si elle n'existe pas)
president["plat_prefere"] = "carbonaras"
president["adresse"]["domicile"] = "appartement"
president["ancien_metier"] = "Président des Etats-Unis"
# supprimer une clé (KeyError si elle n'existe pas)
del president["metier"]

print(president)

# .items() renvoie les paires (clé, valeur) -> déballage dans le for
# for cle, valeur in president.items():
#     print(f"{cle.capitalize()} - {valeur}")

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

utilisateurs[0]["age"] = 57

for utilisateur in utilisateurs:
    for cle, valeur in utilisateur.items():
        print(f"{cle} - {valeur}")
