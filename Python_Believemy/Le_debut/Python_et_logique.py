age = 35
sexe = "femme"
est_majeur = True if age >= 18 else False

# if age >= 18:
#     est_majeur = True
# else:
#     est_majeur = False

print("Bienvenue dans la discothèque")

if age >= 70 or sexe == "homme":
    print("Vous ne pouvez pas entrer")
elif est_majeur:
    print("Vous pouvez entrer")
else:
    passe_droit = input("Avez-vous un passe-droit ? ").lower()

    if passe_droit == "oui":
        print("Vous pouvez entrer")
    else:
        print("Vous ne pouvez pas entrer")
# si la personne a un passe-droit, alors on souhaite lui afficher
# "Vous pouvez entrer", sinon "Vous ne pouvez pas entrer"

# if [CONDITION -> bool]:
#     faire ceci
#     faire cela
#     terminer avec ce code

# Opérateurs de comparaison
#     > - supérieur
#     >= - supérieur ou égal
#     < - inférieur
#     <= - inférieur ou égal
#     != - différent
#     == - égale
#     not - contraire

# Opérateurs logiques
#    and - et
#    or - ou
# 3 - indenter selon les "blocs" de code

prenom = "Elon"
nom = "Musk"
age = input("Quel est votre age ? ")
citation_preferee = "On va aller sur Mars parce que j'aime les mars"

if age.isdigit():
    age = int(age)
    print("Bonjour !")

print(citation_preferee.lower().count("mars"))

# islower - si une chaîne est en minuscule
# isupper - si une chaîne est en majuscule
# istitle - si une chaîne est en "title"
# (pas de iscapitalize) - texte == texte.capitalize()
# isdigit - si une chaîne est un nombre
# count - retourner le nombre d'occurrences d'une sous-chaîne

numero = input("Quel est votre numéro ? ")

if not numero.isdigit():
    print("Votre numéro est incorrect")
else:
    numero = int(numero)

# Le numéro de téléphone personnel de quelqu'un
# si le numéro n'est pas un nombre
#     votre numéro est incorrect
# sinon
#    convertir le numéro en nombre
