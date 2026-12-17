def a_triangle(a,b,c):
   return a+b>c and b+c>a and a+c>b

def a_triangle(a,b,c):
    if not a_triangle :
        return false
    if c>a and c>b:
        return c**2 == a**2 + b**2
    if a>b and a>c:
        return a**2 == b**2 + c**2
    if b>a and b>c:
        return b**2 == a**2 + c**2

print(a_triangle(5,3,4))
print(a_triangle(1,3,4))
    
