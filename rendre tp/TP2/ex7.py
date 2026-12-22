name1 = input('donner le nom de 1er person: ')
name2 = input('donner le nom de 2er person: ')
name3 = input('donner le nom de 3er person: ')
age1 = int(input(f"donner le age de {name1}"))
age2 = int(input(f"donner le age de {name2}"))
age3 = int(input(f"donner le age de {name3}"))

if age1>age2:
    if age1>age3:
       print(name1)
    else:
        print(name3)

elif age3> age2: # age1<age2<age3
    print(name3)
else:
    print(name2)

