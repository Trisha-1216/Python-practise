n = int(input("Enter the no.of elements:"))
arr = []
for i in range (n):
    a = int(input("Enter an element"))
    arr.append(a)
print("array:",arr)

arr.sort()
print("sorted array:",arr)

del arr[-2]
print(arr)
