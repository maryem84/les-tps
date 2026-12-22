gA = {"Python", "C", "SQL", "Git"} 
gB = {"Python", "Java", "SQL", "Linux"} 
print(" les compétences communes:", gB.intersection(gA))
print("les compétences propres au groupe A:",gA.difference(gB))
print("les compétences propres au groupe B:",gB.difference(gA))
print ( gB.difference(gA)| gA.difference(gB)  | gB.intersection(gA) )

if gB == gA:
    print (" le groupe A possède toutes les compétences du groupe B")
else:
    print (" le groupe A ne possède pas  toutes les compétences du groupe B")

