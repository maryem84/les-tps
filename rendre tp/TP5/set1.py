service_A = {"P001", "P002", "P003", "P004", "P005"}
service_B = {"P003", "P004", "P006", "P007"}
# 1. Afficher les patients du service A.
print("Patients du service A :", service_A)
# 2. Afficher les patients du service B.
print("Patients du service B :", service_B)
# 3. Identifier les patients suivis par les deux services.
print("Patients suivis par les deux services :", service_A & service_B)
# 4. Identifier les patients suivis uniquement par le service A.
print("Patients suivis uniquement par le service A :", service_A - service_B)
# 5. Identifier les patients suivis uniquement par le service B.
print("Patients suivis uniquement par le service B :", service_B - service_A)
# 6. Identifier tous les patients suivis par au moins un des deux services.
print("Patients suivis par au moins un des deux services :", service_A | service_B)
# 7. Calculer le nombre total de patients distincts.
print("Nombre total de patients distincts :", len(service_A | service_B))