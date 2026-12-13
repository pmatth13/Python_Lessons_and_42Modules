# Chat
# Chien

# Ils ont des caractéristiques semblables
# nombre_de_pattes
# nombre_yeux
# poils
# boire
# manger


# parent
class Animal:
    def __init__(self, nombre_de_pattes, nombre_yeux, poils, nom):
        self.nombre_de_pattes = nombre_de_pattes
        self.nombre_yeux = nombre_yeux
        self.poils = poils
        self.nom = nom

    def boire(self):
        print(f"{self.nom} est en train de boire.")

    def manger(self):
        print(f"{self.nom} est en train de manger.")


# enfant
class Chat(Animal):
    def __init__(self, nombre_de_pattes, nombre_yeux, poils, nom,
                 aime_herbe_chat):
        super().__init__(nombre_de_pattes, nombre_yeux, poils, nom)

        self.aime_herbe_chat = aime_herbe_chat

    def parler(self):
        print(f"{self.nom} miaule.")


# enfant
class Chien(Animal):
    def __init__(self, nombre_de_pattes, nombre_yeux, poils, nom):
        super().__init__(nombre_de_pattes, nombre_yeux, poils, nom)

    def parler(self):
        print(f"{self.nom} aboie.")


tarzan = Chat(4, 2, "long", "Tarzan", True)
tarzan.boire()
print(tarzan.aime_herbe_chat)

arthus = Chien(4, 2, "long", "Arthus")
arthus.boire()
