patient = ("P001", "Ahmed", 25, 1.75, 70.5) 
# 1. Afficher le tuple complet.
print("Tuple complet :", patient)
# 2. Afficher l'identifiant du patient.
print("Identifiant du patient :", patient[0])
# 3. Afficher le nom du patient.
print("Nom du patient :", patient[1])
# 4. Afficher son âge.
print("Âge du patient :", patient[2])
# 5. Afficher sa taille et son poids.
print("Taille du patient :", patient[3])
print("Poids du patient :", patient[4])
# 6. Afficher le nombre d'éléments du tuple.
print("Nombre d'éléments du tuple :", len(patient))
# 7. Vérifier si le nom "Ahmed" existe dans le tuple.
if "Ahmed" in patient:
    print("Le nom 'Ahmed' existe dans le tuple.")
else:
    print("Le nom 'Ahmed' n'existe pas dans le tuple.")
# 8. Essayer de modifier l'âge du patient. Que constatez-vous ?
#patient[2] = 26  # Cela provoquera une erreur car les tuples sont immuables.Ce qui veut dire que vous ne pouvez pas modifier les éléments d'un tuple après sa création.