# Déclaration de la fonction
def dire_bonjour(prenom, nom):
    print(f"Bonjour {prenom} {nom}")


# Appel de la fonction
dire_bonjour(nom="Nicolas", prenom="Louis")
dire_bonjour("Elon", "Musk")
dire_bonjour("Lisa", "Jobs")

# input("Texte")
# print("Texte")
# Faker("fr_FR")
# join(liste)
# range(0, 6)

# paramètre = une donnée que la fonction s'attend de recevoir
# argument = une donnée que nous donnons à la fonction

# une variable globale
nombre = 0


def ajouter_cinq():
    # sans "global", nombre serait une variable locale
    # (disponible uniquement dans la fonction actuelle)
    # global nombre = on modifie la variable globale
    global nombre
    nombre += 5


print(nombre)
ajouter_cinq()
print(nombre)

# scope
# portée

# return : même chose sans "global"
# une variable globale (nom différent pour garder la trace de "nombre")
total = 0


def ajouter_cinq_return(valeur):
    """Ajoute cinq à un nombre.

    Args:
        valeur: un nombre.

    Returns:
        Un tuple (valeur + 5, 7).
    """
    valeur += 5
    autre_nombre = 7
    # renvoie un tuple (les parenthèses sont implicites)
    return valeur, autre_nombre


print(total)
# déballage : un seul appel, chaque valeur dans sa variable
total, autre_total = ajouter_cinq_return(total)
print(total, autre_total)
