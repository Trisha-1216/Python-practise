a = str(input("enter a word:")).lower()
b = str(input("enter another word:")).lower()
if sorted(a) == sorted(b):
    print("anagram")
else:
    print("not an anagram")
