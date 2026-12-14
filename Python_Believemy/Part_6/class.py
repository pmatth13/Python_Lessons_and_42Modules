class Utilisateur:
    # initialiser un objet
    def __init__(self, pseudo_que_je_recois, biographie):
        # une variable dans une classe : un attribut
        self.pseudo = pseudo_que_je_recois
        self.abonnes = 0
        self.personnes_suivies = 0
        self.biographie = biographie

    # méthode
    def ajouter_un_nouvel_abonne(self):
        self.abonnes += 1
        print("Vous avez un nouvel abonné")


class Voiture:
    # attribut de classe
    nombre_voitures_crees = 0

    def __init__(self, marque, modele, prix, motorisation, nombre_de_portes):
        self.marque = marque
        self.modele = modele
        self.prix = prix
        self.motorisation = motorisation
        self.nombre_de_portes = nombre_de_portes
        Voiture.nombre_voitures_crees += 1

    def __str__(self):
        return (f"Cette voiture est une {self.marque} {self.modele} "
                f"de {self.prix} euros avec une motorisation de "
                f"{self.motorisation} chevaux et "
                f"{self.nombre_de_portes} portes.")

    # méthode de classe : reçoit la classe (cls) au lieu de l'objet (self)
    @classmethod
    def tesla_model_3(cls):
        return cls("tesla", "model 3", 50000, 500, 5)

    @classmethod
    def peugeot_rcz(cls):
        return cls("peugeot", "rcz", 30000, 300, 2)

    @staticmethod
    def recevoir_bilan():
        print(f"L'usine a construit {Voiture.nombre_voitures_crees} "
              "voitures depuis sa création.")


tesla_model_3 = Voiture.tesla_model_3()
peugeot_rcz = Voiture.peugeot_rcz()
print(tesla_model_3)

milrer = Utilisateur("Milrer", "Ma biographie est fun.")
elon = Utilisateur("Elon", "Je suis un créateur de voitures et de fusées.")
# Utilisateur.ajouter_un_nouvel_abonne(elon)

# Programmation Orientée OBJET
# Une méthode est juste une fonction à l'intérieur d'une classe

# snake_case : variables, fonctions
# PascalCase : classes
