
def changecase(func):
    def inner():
        return func().upper()
    return inner


def greeting(func):
    def inner():
        return "hello "+ func()+" welcome!"
    return inner
@greeting
@changecase

def function():
    return "deepu"

print(function())

