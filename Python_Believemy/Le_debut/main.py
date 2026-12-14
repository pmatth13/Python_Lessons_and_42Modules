# print("C'est les vacances\nDirection Tokyo")
# input("Vous devez renseigner votre \"prenom\"")

# print(input("Quel est ta destination de rêve ?"))

# pays = input("Quelle est votre pays de destination de rêve ? ")
# print(pays, "quel beau pays !")

prenom = input("Quel est votre prénom ? ")
nom = input("Quel est votre nom ? ")
age = input("Quel est votre âge ? ")
# print("Bonjour", prenom, nom,"Vous avez vraiment", age,"ans ?")
print(f"Bonjour {prenom} {nom}, vous avez vraiment {age} ans ?")

# Les types natifs - les types à la base de tout

pays = "JAPON"  # chaîne de caractères (string)
age = 24  # nombre / entier (int)
pi = 3.14  # nombre / flottant (float)
est_majeur = True  # Boolean (bool)

nombre_de_personnes_sur_terre = 7_000_000_000
# print(nombre_de_personnes_sur_terre)
print(pays, type(pays))

# age = str(age)
# int() float()
print("Vous avez " + str(age) + " ans.")

# On compte à partir de 0 en programmation

# ADDITION (+)
a = b = c = 5

a = a + 5
print(a)

# SOUSTRACTION (-)
b = b - 1
print(b)

# MULTIPLICATION (*)
c = c * 3
print(c)

# DIVISION (/)
print(7 / 3)

# RESTE DE DIVISION (%)
print(7 % 3)

# QUOTIENT DE DIVISION (//)
print(7 // 3)

# EXPONENTIATION (**)
print(5**3)

# Mélanger les opérations est possible
print(((5*(3/2))**5)-1)

titre_du_film = "-the social network-"
mon_site = "https://believemy.com"

print(titre_du_film.rstrip("-"))

# MODIFIER LA CASSE :
# upper : majuscules
# lower : minuscules
# capitalize : majuscule sur la première lettre
# title : majuscule sur chaque mot

# REMPLACER
# replace : remplacer une partie
# strip : retirer des caractères
# lstrip : retirer des caractères - gauche
# rstrip : retirer des caractères - droite
