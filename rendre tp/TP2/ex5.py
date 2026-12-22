n = float(input("donner le note"))
if n<0 or n>20:
    print(f"{n} ne appartienent pas a [0,20]")
else:
    print("{n} appartienent a [0,20]")
