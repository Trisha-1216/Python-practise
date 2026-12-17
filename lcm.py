a = int(input("enter the first number:"))
b = int(input("enter the second number:"))

lcm = max(a,b)

while lcm % a != 0 or lcm % b != 0 :
    lcm = lcm+1

print("lcm=",lcm)
