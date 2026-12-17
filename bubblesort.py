n1 = int(input("enter the no.of elements:"))
arr1=[]
for i in range (n1):
    a = int(input("enter the elements:"))
    arr1.append(a)
n2 = int(input("enter the no.of elements:"))
arr2=[]
for i in range (n2):
    b = int(input("enter the elements:"))
    arr2.append(b)

for i in range (n1):
    for j in range (i+1,n1):
        if arr1[i] > arr1[j]:
            arr1[i],arr1[j] = arr1[j],arr1[i]

for i in range (n2):
    for j in range (i+1,n2):
        if arr2[i] > arr2[j]:
            arr2[i],arr2[j] = arr2[j],arr2[i]

print("array1:",arr1)
print("array2:",arr2)

merged=[]
merged = arr1 + arr2
print("merged array:",merged)

for i in range (len(merged)):
    for j in range (i+1,len(merged)):
        if merged[i] > merged[j]:
            merged[i],merged[j] = merged[j],merged[i]
print("sorted merged array:",merged)
