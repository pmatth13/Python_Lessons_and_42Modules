# Tableaux
liste = ["Iron Man", "Robert Downey JR", 50, True]
# ne pas nommer une variable "tuple" : ça masque la fonction tuple()
mon_tuple = ("Iron man", "Robert Downey JR", 50, True)

# taille en mémoire (en octets) : le tuple est plus léger
print(liste.__sizeof__())
print(mon_tuple.__sizeof__())

print(mon_tuple[0])

# Les différences entre les listes et les tuples

# - Le tuple ne peut pas être modifié (mon_tuple[0] = "x" -> TypeError)
# - Le tuple a une taille fixe (on ne peut pas ajouter des éléments)
