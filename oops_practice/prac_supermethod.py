class person:
    def __init__(self,name):
        self.name = name 

class employee(person):
    def __init__(self,name,salary):
        super().__init__(name)
        self.salary = salary

    def show(self):
        print("Name : ",self.name)
        print("salary : ",self.salary)


e = employee("deepu",25)
e.show()

