liste_de_pays = [
    'France',
    'Canada',
    'Japon',
    'Etats-Unis',
    'Russie',
    'Ukraine',
    'Suisse',
    'Belgique',
    'Maroc',
    'Islande',
    'Chine',
    'Inde',
]

# print(f"{pays[0]} {pays[1]} {pays[2]}")

for pays in liste_de_pays:
    index = liste_de_pays.index(pays)
    liste_de_pays[index] = pays.upper()

for i in range(len(liste_de_pays)):
    print(f"#{i} : {liste_de_pays[i]}")

# print(liste_de_pays)

# Boucler sur tous les pays
# Transformer le nom du pays en majuscule dans la liste d'origine

jeu_en_cours = True
numero = 0

while jeu_en_cours:
    print(f"Ceci est la phrase #{numero}")
    numero += 1

    if numero == 500:
        jeu_en_cours = False

nb = 0

while True:
    print(f"Ceci est la phrase #{nb}")
    nb += 1

    if nb == 500:
        pass

    if nb == 1000:
        break

# break : sort immédiatement de la boucle
# continue : saute la fin du tour, passe au tour suivant
# pass : ne fait rien (bloc vide autorisé)

mes_sites_preferes = [
    "youtube",
    "believemy",
    "tiktok",
    "google",
    "qwant",
    "facebook",
]

site_a_ajouter = input("Quel site souhaitez-vous ajouter ?\n\n")

for site in mes_sites_preferes:
    if site == site_a_ajouter:
        print("Ce site existe déjà")
        break
else:
    # Exécuté seulement si la boucle va jusqu'au bout,
    # c'est-à-dire sans être interrompue par un break.
    mes_sites_preferes.append(site_a_ajouter)

print(", ".join(mes_sites_preferes))

eleves = [
    ["Elon", "Musk", 19],
    ["Angela", "Dupont", 10],
    ["Bill", "Gates", 20],
    ["Barack", "Obama", 5],
    ["Céline", "Dion", 20],
    ["Louis", "De la fontaine", 1],
]

# prenoms_des_eleves = []

# for eleve in eleves:
#     prenoms_des_eleves.append(eleve[0])

prenoms_des_eleves = [eleve[0] for eleve in eleves]
bons_eleves = [eleve for eleve in eleves if eleve[2] >= 14]

# any() -> True si au moins un élément est vrai
# all() -> True si tous les éléments sont vrais

notes = [eleve[2] for eleve in eleves]
print(any(note >= 10 for note in notes))
