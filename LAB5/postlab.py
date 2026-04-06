matrix=[[1,2,3],[4,5,6],[7,8,9]]
print("Matrix:")
for row in matrix: print(row)
flat=[x for row in matrix for x in row]
print("Flattened:",flat)
for i,val in enumerate(['a','b','c'],start=1):
    print(i,val)
nested=[[j*i for j in range(1,4)] for i in range(1,4)]
print("Multiplication table:",nested)
