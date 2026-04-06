class Student:
    college="KL University"
    def __init__(self,name,roll,gpa):
        self.name=name; self.roll=roll; self.gpa=gpa
    def __str__(self):
        return f"{self.name} ({self.roll}) GPA:{self.gpa}"
    def grade(self):
        return "A" if self.gpa>=9 else "B" if self.gpa>=7 else "C"

s1=Student("Alice","21BCE001",9.2)
s2=Student("Bob","21BCE002",7.8)
print(s1,"->",s1.grade())
print(s2,"->",s2.grade())
print("College:",Student.college)
