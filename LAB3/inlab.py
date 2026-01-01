a=int(input("Enter side 1: "))
b=int(input("Enter side 2: "))
c=int(input("Enter side 3: "))
x,y,z=sorted([a,b,c])
if x*x + y*y == z*z:
    print("Right triangle")
else:
    print("Not a right triangle")



n=5
for i in range(1,n+1):
    print("* "*i)
for i in range(n-1,0,-1):
    print("* "*i)
