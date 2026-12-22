equipements = {"ECG001": "Fonctionnel","IRM001": "En maintenance","SCN001": "Fonctionnel","ECH001": "Hors service"}
print("l'état de l'équipement 'IRM001':",equipements.get("IRM001"))
equipements["DEF001"]="Fonctionnel"
equipements["ECH001"]= "En maintenance"
del equipements["SCN001"]
print(" les equipements a l'état Fonctionnel:")
s=0
for i in equipements:
    if equipements.get(i)== "Fonctionnel":
        print(i)
        s+=1
print("le nombre des equipments:", len(equipements))
print("le nombre des équipments Fonctionnel:", s)

