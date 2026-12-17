a = str(input("Enter a word:"))
result = ""
for ch in a: 
   if ch not in result:
       
       result += ch
print("after removing duplicates:",result)
