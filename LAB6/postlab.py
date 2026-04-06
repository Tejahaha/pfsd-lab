name,age,gpa="Alice",20,9.5
print(f"Name:{name}, Age:{age}, GPA:{gpa:.1f}")
print("Name:{}, Age:{}, GPA:{:.1f}".format(name,age,gpa))
words=("python","is","fun")
print(" ".join(words))
pairs=tuple((i,i**2) for i in range(5))
print("Pairs:",pairs)
print("Sorted desc:",sorted([5,2,8,1,9],reverse=True))
