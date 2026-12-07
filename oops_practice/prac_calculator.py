
class calculator:
    def add(self,a,b):
        return a+b
    def subtract(self,a,b):
        return a-b
    def multiply(self,a,b):
        return a*b
    def division(self,a,b):
        if b == 0:
            return "denominator is 0, it is undefined"
        return a/b

c = calculator()
print(c.add(10,5))
print(c.subtract(10,5))
print(c.multiply(10,5))
print(c.division(10,5))
print(c.division(10,0))