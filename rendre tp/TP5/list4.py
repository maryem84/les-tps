patient_A = [36.8, 37.2, 37.0, 36.9] 
patient_B = [37.1, 38.0, 37.5, 37.3] 
fusion = patient_A + patient_B
moyenne = sum(fusion) / len(fusion)
max_value = max(fusion)
min_value = min(fusion)
print("Mesures supérieures à 37.5 :")
for mesure in fusion:
    if mesure > 37.5:
        print(mesure)
fusion_triee = sorted(fusion)