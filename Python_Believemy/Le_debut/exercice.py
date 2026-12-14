# Récupérer le nombre de mensualités
engagement = input("Combien de mensualité souhaitez-vous ? ")
# Récupérer le montant à emprunter
montant = input("Combien d'euros voulez-vous emprunter ? ")
# Calculer le total à rembourser
total = int(montant) * 15 / 100 + int(montant)
# Calculer le montant des mensualités
mensualite = total / int(engagement)
# Afficher la simulation
print(f"Le montant par mois à rembourser est de {mensualite:.2f} euros, "
      f"pour un total de {total} euros "
      f"avec un engagement de {engagement} mois")
print(f"	-> {total} euros")
# IMPORTANT : ARRONDIR à deux chiffres après la virgule
