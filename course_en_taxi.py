
prix = float(input("Prix au compteur : "))
heure = int(input("Heure (0 à 23) : "))

if prix < 0 or heure < 0 or heure > 23:
    print("Erreur")

elif heure >= 20 or heure < 6:
    prix = prix * 1.5
    print("À payer :", format(prix, ".2f"), "DH")

else:
    print("À payer :", format(prix, ".2f"), "DH")