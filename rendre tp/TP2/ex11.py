j = {0:"dimanche",1:"lundi",2:"mardi",3:"mercredy",4:"jeudi",5:"vendredi",6:"samedi"}
try:
    a = int(input("donner un numéro entre 1 et 7: "))
    print(j[a])
except KeyError:
    print("ENTRE 1 ET 7!")
