arr = list(map(int,input("enter elements:").split()))
print(arr)

frequency = {}

for num in arr:
    if num in frequency:
        frequency[num] += 1

    else:
        frequency[num] = 1

for key,value in frequency.items():
    print(key, "occurs" , value , "times")
