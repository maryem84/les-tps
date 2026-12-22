f=[72,75,80,78,85,90,76,82]
print(f)
a=int(input("Enter a new frequency to add to the list: "))
f.append(a)
print(f)
#order the list in ascending order
f.sort()
print("Ascending:", f)
#order in descending order
f.sort(reverse=True)
print("Descending:", f)
#Numbers equal to 80
b = f.count(80)
print("Number of frequencies equal to 80:", b)
#Shearch if 90 in the list
if 90 in f:
    print("90 is in the list")
else:
    print("90 is not in the list")    
#Numbers greater than 80
c=0
l=[]
for i in range(len(f)):
    if f[i]>80:
        c+=1
        l.append(f[i])
print("Number of frequencies greater than 80:", c)
print("Frequencies greater than 80:", l)
print("Average frequency:", sum(f)/len(f))