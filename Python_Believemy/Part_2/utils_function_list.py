import random

notes_des_eleves = [1, 15, 20, 8, 14, 9, 15, 6, 10, 0.4]
paniers = [
    "chocolat",
    "pâtes",
    "confiture",
    "croissants",
    "petits pains au chocolat"
]

# Récupérer le minimum d'une liste
print(min(notes_des_eleves))

# Récupérer le maximum d'une liste
print(max(notes_des_eleves))

# Mélanger une liste
random.shuffle(notes_des_eleves)
print(notes_des_eleves)

# Tirer au hasard un élément
print(random.choice(notes_des_eleves))

# Assembler les éléments d'une liste en une chaîne de caractères
panier_assemble = ", ".join(paniers).capitalize()
print(panier_assemble)

# Créer une liste d'éléments à partir d'une chaîne de caractères
panier_reassemble = panier_assemble.lower().split(", ")
print(panier_reassemble)

# Retrouver l'index d'un élément
print(notes_des_eleves.index(20))

# Compter le nombre d'occurrences
print(notes_des_eleves.count(15))

# Trier une liste (renvoie une nouvelle liste triée, l'originale ne bouge pas)
print(sorted(notes_des_eleves, reverse=True))

# Savoir si un élément est dans une liste
print("courgettes" in paniers)
