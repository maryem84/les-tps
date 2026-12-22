patients = {    "P001": {        "nom": "Ahmed",        "age": 25,        "temperature": 37.1    },    "P002": {        "nom": "Sara",        "age": 30,        "temperature": 36.8    },    "P003": {        "nom": "Youssef",        "age": 40,        "temperature": 37.5    }} 
# 1. Afficher les informations de tous les patients.
for id, infos in patients.items():
    print(f"Patient {id} : {infos}")
# 2. Afficher le nom du patient "P002".
print("Nom du patient 'P002' :", patients["P002"]["nom"])
# 3. Afficher la température du patient "P003".
print("Température du patient 'P003' :", patients["P003"]["temperature"])
# 4. Ajouter un quatrième patient.
patients["P004"] = {"nom": "Fatima", "age": 35, "temperature": 36.9}
# 5. Modifier l'âge du patient "P001".
patients["P001"]["age"] = 26
# 6. Calculer la température moyenne des patients.
moyenne = sum(p["temperature"] for p in patients.values()) / len(patients)
print("Température moyenne des patients :", moyenne)
# 7. Afficher les patients dont la température enregistrée est supérieure à 37.0.
print("Patients avec une température supérieure à 37.0 :")
for id, infos in patients.items():
    if infos["temperature"] > 37.0:
        print(f"  {id} : {infos['nom']} - {infos['temperature']}")
# 8. Afficher le nombre total de patients.
print("Nombre total de patients :", len(patients))