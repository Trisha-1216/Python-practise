n = int(input("enter the no.of elements:"))
arr1 = []
for i in range(n):
    a = int(input("enter the elements:"))
    arr1.append(a)
start = 0
end = n-1
while start < end :
    arr1[start],arr1[end] = arr1[end],arr1[start]
    start += 1
    end -= 1
print("reverse array:",arr1)
