A = float(input("Saisir la valeur de A : "))
B = float(input("Saisir la valeur de B : "))
C = float(input("Saisir la valeur de C : "))
if A == 0:
    if B == 0:
        if C == 0:
            print("L'équation a une infinité de solutions")
        else:
            print("L'équation n'a pas de solution ∅")
    else:
       x=-C/B
       print("L'équation a une solution unique.",x)
else:
    d = B**2 - 4*A*C
    if d < 0:  
     x1 = (-B + (-d)**0.5 * 1j) / (2*A)
     x2 = (-B - (-d)**0.5 * 1j) / (2*A)
     print("x1 =", x1)
     print("x2 =", x2)
    elif d == 0:
        print("L'équation a une solution unique. Ensemble des solutions : {", -B/(2*A), "}")
    else:
        x1 = (-B + d**0.5) / (2*A)
        x2 = (-B - d**0.5) / (2*A)
        print("L'équation a deux solutions . Ensemble des solutions : ",x1,"",x2)