a=int(input("Enter a: "))
b=int(input("Enter b: "))

print("Arithmetic:", a+b, a-b, a*b, a/b, a//b, a%b)
print("Relational:", a>b, a<b, a==b, a!=b, a>=b, a<=b)
print("Logical:", a>0 and b>0, a>0 or b>0, not(a>0))
print("Bitwise:", a&b, a|b, a^b, a<<1, a>>1)
