nombre = int(input("Entrez un entier positif : "))
temp = nombre
nb_chiffres = 0

while temp > 0:
    nb_chiffres += 1
    temp //= 10

temp = nombre
somme = 0

while temp > 0:
    chiffre = temp % 10
    puissance = 1
    for _ in range(nb_chiffres):
        puissance *= chiffre
    somme += puissance
    temp //= 10

if somme == nombre and nombre >= 0:
    print(f"{nombre} est un nombre d'Armstrong.")
else:
    print(f"{nombre} n'est pas un nombre d'Armstrong.")