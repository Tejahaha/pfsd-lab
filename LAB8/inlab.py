import sys,json,re
print("Python:",sys.version[:6])
data={"name":"Alice","age":20}
j=json.dumps(data,indent=2)
print(j)
parsed=json.loads(j)
print(parsed["name"])
text="I have 3 cats and 2 dogs"
print("Numbers:",re.findall(r'\d+',text))
print("Replaced:",re.sub(r'\d+',"N",text))
