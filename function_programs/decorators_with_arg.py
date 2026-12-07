def changecase(func):
    def inner(x):
        return func(x).upper()
    return inner



@changecase
def function(name):
    return "Hello MR."+name

print(function('deepu'))