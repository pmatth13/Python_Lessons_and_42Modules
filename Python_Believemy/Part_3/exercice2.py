print("Bienvenue dans le calculateur de moyenne scolaire pour le bac général"
      " !\n")

MATIERES = [
    ["Spécialité", 8],
    ["Langue vivante principale", 6],
    ["Langue vivante secondaire", 6],
    ["Histoire-géographie", 6],
    ["Enseignement scientifique", 6],
    ["EPS", 6],
    ["EMC", 2],
    ["Francais écrit", 5],
    ["Francais oral", 5],
    ["Philosophie", 8],
    ["Grand oral", 10],
    ["Spécialité 1", 16],
    ["Spécialité 2", 16]
]

print("Voici les coefficients actuels :")
for matiere, coef in MATIERES:
    print(f"\t-> {coef} - {matiere}")

notes = []
for matiere, coef in MATIERES:
    note = float(input(f"Quel est votre moyenne pour : {matiere} ?\n"))
    notes.append(note)

total = 0
for i in range(len(MATIERES)):
    total += MATIERES[i][1] * notes[i]

sum_coef = 0
for matiere, coef in MATIERES:
    sum_coef += coef

total = total / sum_coef
total = round(total, 2)

print(f"Votre moyenne cette année est de {total}")
