N = int(input("Entrez la limite N : "))
print(f"Nombres parfaits entre 1 et {N} :")

for num in range(1, N + 1):
    somme_diviseurs = 0
    for i in range(1, num):
        if num % i == 0:
            somme_diviseurs += i
    if somme_diviseurs == num:
        print(num)