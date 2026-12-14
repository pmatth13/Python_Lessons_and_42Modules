import random
import sys

Pierre = 0
Feuille = 1
Ciseaux = 2

tab = [Pierre, Feuille, Ciseaux]

player_one = int(input("Pierre = 0 ? Feuille = 1 ? Ciseaux = 2 ? "))
player_two = random.choice(tab)

if player_one == 0:
    print("Vous avez choisi Pierre.")
elif player_one == 1:
    print("Vous avez choisi Feuille.")
elif player_one == 2:
    print("Vous avez choisi Ciseaux.")
else:
    sys.exit("Erreur de choix recommencer")

if player_two == 0:
    print("L'ordinateur a choisit Pierre.")
elif player_two == 1:
    print("L'ordinateur a choisit Feuille.")
elif player_two == 2:
    print("L'ordinateur a choisit Ciseaux.")

if player_one == player_two:
    print("Egalité !")
elif player_one == 0 and player_two == 1:
    print("Vous avez perdu !")
elif player_one == 1 and player_two == 2:
    print("Vous avez perdu !")
elif player_one == 2 and player_two == 0:
    print("Vous avez perdu !")
else:
    print("Vous avez gagné !")
