n = int(input("enter the no.of elements:"))
arr = []
for i in range (n):
    a = int(input("enter the elements:"))
    arr.append(a)
print("array:",arr)


b = int(input("enter the position to be replaced:"))
c = int(input("enter the replacing number:"))

temp = arr[b-1]
arr[b-1] = c
print("new array:",arr)


