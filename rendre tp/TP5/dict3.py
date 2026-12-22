constantes = {"temperature": 37.2, "frequence_cardiaque": 78,    "frequence_respiratoire": 16,    "saturation_oxygene": 98}
print('la température:', constantes.get("temperature"))
constantes["frequence_cardiaque"]=82
constantes["pression_arterielle"]=""
print(constantes)
v=list(constantes.values())
m= (constantes["frequence_cardiaque"]+constantes["frequence_respiratoire"]+constantes["temperature"])/3
print(" la moyenne des valeurs numériques du dictionnaire:",m)
l=list(constantes.keys())
print("les noms des constantes:", l)