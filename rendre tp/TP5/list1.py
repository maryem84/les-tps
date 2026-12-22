temperatures = [36.8, 37.1, 37.5, 38.2, 37.9, 37.4]
# 1. Afficher la liste des températures.
print("Liste des températures :", temperatures)
# 2. Afficher la première et la dernière température.
print("Première température :", temperatures[0])
print("Dernière température :", temperatures[-1])
# 3. Afficher la température enregistrée à la troisième heure.
print("Température à la troisième heure :", temperatures[2])
# 4. Ajouter une nouvelle température : 37.2.
temperatures.append(37.2)
print("Liste des températures après ajout :", temperatures)
# 5. Modifier la deuxième température par 37.0.
temperatures[1] = 37.0
print("Liste des températures après modification :", temperatures)
# 6. Supprimer la température 38.2.
temperatures.remove(38.2)
print("Liste des températures après suppression :", temperatures)
# 7. Afficher le nombre de températures enregistrées.
print("Nombre de températures enregistrées :", len(temperatures))
# 8. Calculer la température moyenne.
moyenne = sum(temperatures) / len(temperatures)
print("Température moyenne :", moyenne)
# 9. Afficher la température maximale et minimale.
print("Température maximale :", max(temperatures))
print("Température minimale :", min(temperatures))
# 10. Afficher les températures supérieures à 37.5 °C
print("Températures supérieures à 37.5 °C :", [t for t in temperatures if t > 37.5])