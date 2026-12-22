texte = input("Entrez la chaîne principale : ")
motif = input("Entrez le motif à rechercher : ")

trouve = False
indice_trouve = -1

for i in range(len(texte) - len(motif) + 1):
    correspondance = True
    for j in range(len(motif)):
        if texte[i + j] != motif[j]:
            correspondance = False
            break
    if correspondance:
        trouve = True
        indice_trouve = i
        break

if trouve:
    print(f"Le motif '{motif}' est présent à l'indice {indice_trouve}.")
else:
    print(f"Le motif '{motif}' n'est pas présent dans la chaîne.")