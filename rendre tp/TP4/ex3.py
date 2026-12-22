print("Table de multiplication de 1 à 5 :")
for i in range(1, 6):
    ligne = ""
    for j in range(1, 6):
        ligne += f"{i * j:4d}"
    print(ligne)