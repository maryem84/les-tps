n1 = int(input("donner nombre 1: "))
n2 = int(input("donner nombre 2: "))
if n1 > n2:
    n2 = int(input("donner nombre 3: "))
else:
    n1 = int(input("donner nombre 3:"))
if n1 > n2:
    n2= int(input("donner nombre 4: "))
else:
    n1 = int(input("donner nombre 4:"))
if n1 < n2:
    n1 = int(input("donner nombre 3: "))

print(n1)
