resultat = ("ECG001", "Patient A", 78, "Normal")
# Décomposer le tuple dans quatre variables 
id, nom, frequence, resultat = resultat
# Afficher chaque variable séparément 
print(id)
print(nom)
print(frequence)
print(resultat)
# Échanger les valeurs de deux variables en utilisant une affectation multiple
frequence, resultat = resultat, frequence
# Créer un nouveau tuple contenant l'identifiant, la fréquence et le résultat
nouveau_tuple = (id, frequence, resultat) 
# Concaténer ce nouveau tuple avec un autre tuple contenant la date de mesure
date_de_mesure = ("2023-10-01",)
tuple_final = nouveau_tuple + date_de_mesure
print(tuple_final)