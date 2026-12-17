a = str(input("Enter a word:"))
v=0
c=0
vowels=""
consonants=""

for ch in a:
    if ch in "aeiouAEIOU":
        vowels += ch + " "
        v += 1
    else:
        consonants += ch + " "
        c += 1
    
print("vowels:",vowels)
print("no.of:",v)
print("consonants:",consonants)
print("no.of:",c)
