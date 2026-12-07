class person:
    def __init__(self,name,age):
        self.name=name 
        self.__age=age

    def get(self):
        return self.__age

    def set(self,age):
        if age > 0:
            self.__age= age
        else:
            print("Age must be positive")



    

    # def details(self):
    #     print("name : ",self.name)
    #     print("age : ",self.__age)


p = person('deepu',25)
print(p.name)
print(p.get())
p.set(26)
print(p.name)
print(p.get())
