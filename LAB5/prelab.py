nums=[1,2,3,4,5,6,7,8,9,10]
evens=[x for x in nums if x%2==0]
squares=[x**2 for x in nums]
print("Evens:",evens)
print("Squares:",squares)
print("Odd squares:",[x**2 for x in nums if x%2!=0])
