equip = ["ECG", "IRM", "Scanner", "Échographe", "Moniteur multiparamétrique"] 
print("Tous les équipements :")
for eq in equip:
    print(eq)
equip.append("Défibrillateur")
equip.remove("Scanner")
if "ECG" in equip:
    print("ECG existe dans la liste.")
else:
    print("ECG n'existe pas dans la liste.")
print("Équipements avec plus de 8 caractères :")
for eq in equip:
    if len(eq) > 8:
        print(eq)
print(f"Nombre total d'équipements : {len(equip)}")
equip_copy = equip.copy()
print("Liste originale :")
for eq in equip:
    print(eq)
print("Liste copiée :")
for eq in equip_copy:
    print(eq)
