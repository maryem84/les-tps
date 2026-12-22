p = {"id": "P001","nom": "Ahmed","age": 25,"taille": 1.75,"poids": 70.5,    "groupe_sanguin": "O+"} 
print("le nom du patient:",p.get("nom"))
print("l' age du patient:",p.get("age"))
print('le groupe songuin du patient:',p.get("groupe_sanguin"))
p["poids"]=72.0
p["sexe"]="M"
del p["taille"]
k=list(p.keys())
v=list(p.values())
print("les clés :", k)
print("les valeurs:", v)
s=0
for i in p:
    print(i,":",v[s])
    s+=1

