# annotations de type : indicatives, Python ne les vérifie pas à l'exécution
# vérification avec mypy : python -m mypy Part_4/annotation_de_type.py
def soustraction(nombre_a: float, nombre_b: float = 5) -> None:
    print(nombre_a - nombre_b)


prenom: str = "Elon"

# -> None : la fonction ne renvoie rien, donc pas de print() autour
soustraction(5, 7)
