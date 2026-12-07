
#this is one method 
""" class student:
    count = 0
    def __init__(self,name,age):
        self.name = name
        self.age = age
        student.count += 1

 
s1 = student("ravi",28)
s2 = student("sumanth",27)
s3 = student("ganesh",26)
s4 = student("aadharsh",23)

print("How many objects are created :",student.count) """

#another method

class student:
    count = 0


    def __init__(self,name):
        self.name=name
        student.count+=1


    
    def get_count(cls):
        return cls.count

s = student("ravi")
s = student("deepu")
s = student("ra")
s = student("rvi")
s = student("sumanth")

    
print(s.get_count())

