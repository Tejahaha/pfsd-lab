s=input()
out=[]
for b in s.split(","):
    if int(b,2)%5==0:
        out.append(b)
print(",".join(out))
