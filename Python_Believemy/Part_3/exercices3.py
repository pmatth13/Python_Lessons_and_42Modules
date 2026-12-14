import random

lettres = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l',
           'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x',
           'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K',
           'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X',
           'Y', 'Z']
nombres = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symboles = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

print("Bienvenue dans le générateur de mot de passe !\n\n")
letter = int(input("Combien de lettres souhaitez-vous ? "))
number = int(input("combien de nombres souhaitez-vous ? "))
symbol = int(input("Combien de symboles souhaitez-vous ? "))

mdp = []
i = 0
while i < letter:
    mdp.append(random.choice(lettres))
    i += 1
i = 0
while i < number:
    mdp.append(random.choice(nombres))
    i += 1
i = 0
while i < symbol:
    mdp.append(random.choice(symboles))
    i += 1

random.shuffle(mdp)
print(f"\n\nVoici votre mot de passe : {"".join(mdp)}")


# mdp = []
# for _ in range(letter):
#    mdp.append(random.choice(lettres))
# for _ in range(number):
#    mdp.append(random.choice(nombres))
# for _ in range(symbol):
#     mdp.append(random.choice(symboles))
#
# random.shuffle(mdp)
# mot_de_passe = "".join(mdp)
#
# print(f"\n\nVoici votre mot de passe : {mot_de_passe}")
