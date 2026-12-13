print(
    "\n\n===================Bienvenue sur votre calculateur d'IMC"
    + "===================".upper())

height = input("Quel est votre taille en mètre ? ")
weight = input("Quel est votre poids en kg ? ")
imc = int(weight) / float(height) ** 2
imc = round(imc, 1)

if imc < 18.5:
    print(f"Vous avec un IMC de {imc}, vous devriez manger un peu plus")
elif imc >= 18.5 and imc <= 24.9:
    print(f"Vous avec un IMC de {imc}, continuez à manger ainsi")
elif imc >= 25 and imc <= 29.9:
    print(f"Vous avec un IMC de {imc}, limitez un peu vos grignotages")
elif imc >= 30 and imc <= 34.9:
    print(f"Vous avec un IMC de {imc}, vous devriez essayer de marcher un peu "
          f"plus")
else:
    print(f"Vous avec un IMC de {imc}, vous devriez aller voir "
          f"un nutritionniste")
