from functools import reduce
lst=[3,1,4,1,5,9,2,6]
print("Sorted:",sorted(lst))
print("Max/Min/Sum:",max(lst),min(lst),sum(lst))
print("Doubled:",list(map(lambda x:x*2,lst)))
print("Filter>3:",list(filter(lambda x:x>3,lst)))
print("Reduce sum:",reduce(lambda a,b:a+b,lst))
a=[1,2,3];b=['a','b','c']
print("Zip:",list(zip(a,b)))
