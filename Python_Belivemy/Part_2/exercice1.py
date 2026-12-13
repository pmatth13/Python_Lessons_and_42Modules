import random

saisie = input("Qui sont les personnes qui peuvent payer ? \n")
tab = saisie.split(", ")
gagnant = random.choice(tab)
print(f"C'est à {gagnant} de payer pour tout le monde")
