secret_number = 777
number=int(input("Enter a number"))
while number :
    if number != secret_number:
      print("Ha ha! You are stuck in my loop! and enter a number again")
      number = int(input("Enter a number"))
    else:
      print("Well done,muggle! You are free now")
      break
