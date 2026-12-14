phrase = input("Quel texte voulez-vous compter ? \n\n")

mots = phrase.split()

compteur = {}

for mot in mots:
    compteur[mot] = len(mot)

print(f" \n{compteur}")
