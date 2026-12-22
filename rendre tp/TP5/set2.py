ID = ["EQ001","EQ002", "EQ003","EQ002","EQ004","EQ001","EQ005", "EQ003"] 
id=set(ID)
print(id)
print(len(id))
print("le nombre d'éléments de la liste:",len(id))
print("le nombre d'éléments de l'ensemble:",len(ID))
y=len(ID)
x=len(id)
if x<y:
    print("le nombre d'éléments de la liste plus que de l'ensemble")
else:
     print("le nombre d'éléments de la l' ensemble plus que de la liste ")
for i in id:
     print(i,':', ID.count(i))