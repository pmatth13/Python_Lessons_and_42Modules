def additionner(*nombres, nombres_apres_la_virgule):
    """Additionne les nombres passés en arguments.

    Args:
        *nombres: une suite de nombres (reçue sous forme de tuple).
        nombres_apres_la_virgule: le nombre de chiffres après la virgule
            (argument nommé obligatoire, car placé après *nombres).

    Returns:
        L'addition des nombres passés en argument, arrondie.
    """
    total = 0

    for nombre in nombres:
        total += nombre

    return round(total, nombres_apres_la_virgule)


print(additionner(5, 5, 5, 7.5, nombres_apres_la_virgule=0))


def dire_bonjour(**kwargs):
    # kwargs est un dictionnaire : {"pseudo": "Nico"}
    if kwargs.get("pseudo"):
        print(f"Bonjour {kwargs.get('pseudo')}")
    else:
        print('Bonjour')


dire_bonjour(pseudo="Nico")
dire_bonjour()


# valeur par défaut : utilisée si l'argument n'est pas donné
# (les paramètres avec défaut se placent après ceux sans défaut)
def dire_bonjour_defaut(sexe, pseudo="Inconnu"):
    print(f"Bonjour {pseudo}")


dire_bonjour_defaut("homme")
dire_bonjour_defaut("homme", "Nico")
