# Exercice 1 - Part 4 (fonctions) : le chiffre de César

# Couleurs ANSI : séquences d'échappement interprétées par le terminal
# \033[ = début de la séquence, puis code couleur, puis "m"
ROUGE = "\033[31m"
VERT = "\033[32m"
JAUNE = "\033[33m"
CYAN = "\033[36m"
GRAS = "\033[1m"
RESET = "\033[0m"  # revient à la couleur normale (à mettre à la fin)

ENTETE = """
****************************************************************************
*                                                                          *
*             ╔═╗╦ ╦╦╔═╗╔═╗╦═╗╔═╗   ╔╦╗╔═╗   ╔═╗╔═╗╔═╗╔═╗╦═╗               *
*             ║  ╠═╣║╠╣ ╠╣ ╠╦╝║╣     ║║║╣    ║  ║╣ ╚═╗╠═╣╠╦╝               *
*             ╚═╝╩ ╩╩╚  ╚  ╩╚═╚═╝   ═╩╝╚═╝   ╚═╝╚═╝╚═╝╩ ╩╩╚═               *
*                                                                          *
*                        ~ Le chiffre de César ~                           *
*                                                                          *
*    Chiffrement / déchiffrement par décalage des lettres de l'alphabet    *
*                   A → D  ·  B → E  ·  C → F  ·  ...                      *
*                                                                          *
****************************************************************************
"""

print(f"{CYAN}{ENTETE}{RESET}")

alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm',
            'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z',
            'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm',
            'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']


def encrypter(key, message):
    encrypt_word = []
    for letter in message:
        if letter not in alphabet:
            encrypt_word.append(letter)
        else:
            position = alphabet.index(letter)
            position += key
            encrypt_word.append(alphabet[position])
    return "".join(encrypt_word)


def decrypter(key, message):
    decrypt_word = []
    for letter in message:
        if letter not in alphabet:
            decrypt_word.append(letter)
        else:
            position = alphabet.index(letter)
            position -= key
            decrypt_word.append(alphabet[position])
    return "".join(decrypt_word)


try_again = True
while try_again:
    choice = int(input(
        "\nVous souhaitez encrypter (tapez 1) ou decrypter (tapez 2) un "
        "message ? "
    ))
    key = int(input("\nQuel clé souhaitez-vous choisir (entre 1 et 26) ? "))
    message = input("\nQuel est le message à sécuriser ? ").lower()

    if choice == 1:
        print(f"{VERT}{GRAS}{encrypter(key, message)}{RESET}")
    elif choice == 2:
        print(f"{VERT}{GRAS}{decrypter(key, message)}{RESET}")
    else:
        print(f"\n{ROUGE}/!\\ Erreur de choix recommencer /!\\ {RESET}")
        continue
    again = input(f"{JAUNE}Voulez-vous recommencer ? [y/N] {RESET}").lower()
    if again == 'y':
        try_again = True
    else:
        try_again = False
