identifiant = "  p001-2026  " 
# 1. Afficher la chaîne initiale. 
print("Chaîne initiale :", identifiant)
# 2. Supprimer les espaces au début et à la fin. 
identifiant = identifiant.strip()
# 3. Convertir la chaîne en majuscules. 
identifiant = identifiant.upper()
# 4. Remplacer le tiret par un underscore _. 
identifiant = identifiant.replace("-", "_")
# 5. Vérifier si la chaîne commence par "P001". 
if identifiant.startswith("P001"):
    print("La chaîne commence par 'P001'.")
else:
    print("La chaîne ne commence pas par 'P001'.")
# 6. Vérifier si la chaîne contient "2026". 
if "2026" in identifiant:
    print("La chaîne contient '2026'.")
else:
    print("La chaîne ne contient pas '2026'.")
# 7. Afficher le résultat final. 
print("Résultat final :", identifiant)