N = int(input("Entrez la limite N : "))
print(f"Nombres d'Armstrong entre 1 et {N} :")

for num in range(1, N + 1):
    temp = num
    nb_chiffres = 0
    while temp > 0:
        nb_chiffres += 1
        temp //= 10
        
    temp = num
    somme = 0
    while temp > 0:
        chiffre = temp % 10
        puissance = 1
        for _ in range(nb_chiffres):
            puissance *= chiffre
        somme += puissance
        temp //= 10
        
    if somme == num:
        print(num)