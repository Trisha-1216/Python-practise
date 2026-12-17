n = int(input("enter the no.of elements:"))
arr1 = []
arr2 = []
for i in range (n):
    a = int(input("enter the elements:"))
    arr1.append(a)
print("array1:",arr1)

for i in range(n):
    b = int(input("enter the elements:"))
    arr2.append(b)
print("array2:",arr2)

arr1.sort()
print("sorted array1:",arr1)
arr2.sort()
print("sorted array2:",arr2)

sum = arr1 + arr2
print("sum:",sum)
