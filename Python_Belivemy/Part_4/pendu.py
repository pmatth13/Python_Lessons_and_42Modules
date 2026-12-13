import os
import random

import module

# ----------------------------- Constantes ------------------------------ #

SANS_ACCENT = str.maketrans("éèêëàâäîïôöûùüÿç",
                            "eeeeaaaiioouuuyc")

PHRASE_REUSSITE = f"{module.VERT}Bravo ! {module.RESET}"
PHRASE_ECHEC = f"{module.ROUGE}Dommage, réessaie ! {module.RESET}"
PHRASE_LETTRE_UTILISEE = (f"{module.JAUNE}Cette lettre a déjà été utilisée, "
                          f"recommence {module.RESET}")
PHRASE_VICTOIRE = (f"{module.VERT}{module.GRAS}Bravo tu as gagné, "
                   f"nouvelle partie [y/N] ? {module.RESET}")
PHRASE_DEFAITE = (f"{module.ROUGE}{module.GRAS}Dommage tu as perdu cette "
                  f"partie, nouvelle partie [y/N] ? {module.RESET}")

# ------------------------------ Fonctions ------------------------------ #


def dessin_pendu(life):
    """Renvoie le dessin du pendu, coloré selon les vies restantes."""
    if life >= 5:
        couleur = module.VERT
    elif life >= 3:
        couleur = module.JAUNE
    else:
        couleur = module.ROUGE
    erreurs = len(module.PENDU) - 1 - life
    return f"{couleur}{module.PENDU[erreurs]}{module.RESET}"


def jouer():
    hidden_word = random.choice(module.dico)
    word_no_accent = hidden_word.translate(SANS_ACCENT)
    word = ["_ "] * len(hidden_word)

    letter_used = []
    message = ""  # message du tour précédent (vide au 1er tour)

    # --------------------------- Variables ----------------------------- #

    life = len(module.PENDU) - 1  # 7 vies = 7 étapes du dessin
    victoire = 0
    # --------------------------- Boucle de jeu ----------------------------- #
    while "_ " in word:
        # 1. Affichage de l'écran
        os.system("cls")
        print(f"{module.CYAN}{module.LOGO}{module.RESET}\n")
        print(dessin_pendu(life))
        print(f"{module.GRAS}{"".join(word)}{module.RESET}")
        print(f"\n{message}")

        # 2. Saisie du joueur
        letter = input("\nChoisissez une lettre non utilisée : ")

        # 3. Traitement de la lettre
        if letter in letter_used:
            message = PHRASE_LETTRE_UTILISEE
            continue
        letter_used.append(letter)

        for i in range(len(word_no_accent)):
            if letter == word_no_accent[i]:
                word[i] = hidden_word[i] + " "

        if letter in word_no_accent:
            if "_ " not in word:
                message = PHRASE_VICTOIRE
                victoire = 1
                break
            message = PHRASE_REUSSITE
        else:
            life -= 1
            if life == 0:
                message = PHRASE_DEFAITE
                break
            else:
                message = PHRASE_ECHEC
    # 4. Écran de fin
    os.system("cls")
    print(f"{module.CYAN}{module.LOGO}{module.RESET}\n")
    print(dessin_pendu(life))
    if life == 0:
        print(f"Le mot était : {module.GRAS}{hidden_word}{module.RESET}")
    else:
        print(f"{module.GRAS}{"".join(word)}{module.RESET}")
    print(f"\n{message}", end="")
    return victoire


try_again = True
while try_again:
    jouer()
    # la question [y/N] est déjà affichée par l'écran de fin
    again = input().lower()
    if again != 'y':
        try_again = False
