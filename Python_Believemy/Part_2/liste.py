# Les types NATIFS
# int / string / float / bool

# films_preferes = "The Social Network, Le Loup de Wallstreet, Titanic,
#  Avengers : Endgame"

# Créer une liste
films_preferes = [
  "The Social Network",
  "Le Loup De Wallstreet",
  "Titanic",
  "Avengers : Endgame"
]

# Modifier un élément
films_preferes[3] = "Avengers"

# Ajouter un élément
films_preferes.append("Iron Man")

# Supprimer un élément
# films_preferes.pop(0)

# Afficher un élément
print(films_preferes)

# Récupérer le dernier élément
print(films_preferes[-1])

# Récupérer l'avant-dernier élément
print(films_preferes[-2])

# Récupérer une partie [inclu:non inclu]
print(films_preferes[2:5])

# Récupérer une partie (autre possibilité)
print(films_preferes[2:-1])

# Récupérer une partie en sautant des éléments
print(films_preferes[0:6:2])

# Même résultat mais différemment
print(films_preferes[::2])

films_preferes2 = [
  [
    "The Social Network",
    "Regardé des milliers de fois, j'adore ce film",
    [
      "David",
      "Fincher",
      "28 août 1962"
    ],
  ],
  [
    "Le Loup De Wallstreet",
    "Mon avis sur ce film est bon"
  ],
  "Titanic",
  "Avengers : Endgame",
  "Mary Poppins",
  "Interstellar"
]

print(films_preferes2[0])
