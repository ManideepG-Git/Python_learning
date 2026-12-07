
def changecase(func):
    def inner():
        return func().upper()
    return inner


@changecase
def pro():
    return "hello deepu"

print(pro())