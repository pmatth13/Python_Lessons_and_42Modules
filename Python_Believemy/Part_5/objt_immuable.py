# muables : on peut modifier
#   listes, dictionnaires

# immuables : on ne peut pas modifier
#   chaînes de caractères, entier, float, bool, tuple

# objet : une chaîne de caractère, entier, float, bool, liste,
#   dictionnaire, tuple

# liste muable : append() modifie la liste elle-même
panier = []
panier.append("tomate")
print(panier)

# chaîne immuable : lower() renvoie une NOUVELLE chaîne,
# l'originale ne change pas -> affiche "Naruto"
anime_prefere = "Naruto"
anime_prefere.lower()
print(anime_prefere)
# pour garder le résultat : anime_prefere = anime_prefere.lower()
