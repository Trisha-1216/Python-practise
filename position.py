my_list=[2,4,6,8,10,12]
num = int(input("Enter a number:"))

for i in range(len(my_list)):
    if num == my_list[i]:
        print("Element found at position:",i)
        break
else:
    print("Not found")


