
class student:
    def __init__(self,name,age):
        self.name = name
        self.age = age

    def display(self):
        print("Name : ",self.name)
        print("age : ",self.age)

s = student("ravi",28)
s.display()

