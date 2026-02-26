#class without constructor
class students():
    def students(self):
        print("hi! i am student of computer science")
s1=students()
s1.students()
s2=students()
s2.students()
#class with constructor
class student(students):
    def __init__(self,name,department):
        self.name=name
        self.department=department
    def __del__(self):
        print(self.name+" student object is deleted")
    def info(self):
        return f"{self.name} {self.department}"
student1=student("ALi","Computer Science")
student2=student("Memoona","Computer Science")
print(student1.info())
print(student2.info())
del student1