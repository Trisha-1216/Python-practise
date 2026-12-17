n = int(input("enter the no.of elements:"))
arr = []
for i in range (n):
    a = int(input("enter the elements:"))
    arr.append(a)
print("array:",arr)

largest = arr[0]
smallest = arr[0]

for i in arr :
    if i > largest :
        largest = i

    if i < smallest :
        smallest = i

print("largest:",largest)
print("smallest:",smallest)
