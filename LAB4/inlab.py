lst=[1,2,3]
print("Start:",lst)

lst.append(4)
print("append:",lst)

lst.extend([5,6])
print("extend:",lst)

lst.insert(1,10)
print("insert:",lst)

lst.remove(10)
print("remove:",lst)

x=lst.pop()
print("pop:",x,lst)

lst2=lst.copy()
print("copy:",lst2)

print("index of 2:",lst.index(2))
print("count of 2:",lst.count(2))

lst.sort()
print("sort:",lst)

lst.reverse()
print("reverse:",lst)

lst.clear()
print("clear:",lst)
