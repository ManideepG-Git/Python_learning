
class employee:
    def __init__(self,name,salary):
       self.name = name
       self.salary= salary

    def show(self):
        print("Name : ",self.name,end = " ")
        print("salary : ",self.salary)

emp1 = employee("Ganesh",100000)
emp2 = employee("Deepu",200000)

emp1.show()
emp2.show()