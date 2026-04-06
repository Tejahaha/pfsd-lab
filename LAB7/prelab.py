d={"name":"Alice","age":20,"grade":"A"}
print(d["name"])
print(d.get("gpa",0.0))
d["gpa"]=9.5
print(d.keys(),d.values())
d.update({"age":21,"dept":"CSE"})
del d["grade"]
print(d)
print("name" in d)
