print(
    "\n\n===================Bienvenue dans la Python"
    + "Burguer Fast Food ! ===================\n")

print("TARIFS")
print("	- Hamburger de base (pain) : 3 euros")
print("	- Tranche de froamge : 2 euros")
print("	- Steack : 3 euros")
print("	- Supplément oignons grillés : 1.5 euros\n\n")

hamburger = 3
cheese = 2
steack = 3

cheese_nb = input("Combien de tranches de fromage souhaitez-vous ? ")
steack_nb = input("Combien de steack souhaitez-vous ? ")
onion_nb = input("Désirez-vous le supplément avec les oignons "
                 "grillés ? \n").lower()
if onion_nb == "oui":
    onion_nb = 1.5
else:
    onion_nb = 0

total_cheese = cheese * int(cheese_nb)
total_steack = steack * int(steack_nb)
total = hamburger + total_cheese + total_steack + onion_nb
print("Merci pour votre commande dans la python Burger Fast Food.")
print(f"TOTAL TTC : {total} euros.")
