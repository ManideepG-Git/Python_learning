
a = int(input("Enter first Number :"))
b = int(input("Enter second Number :"))
c = int(input("Enter third Number :"))

if a>b and a>c :
    print(a,"First Number is largest")
elif b>a and b>c :
    print(b,"Second Number is largest")
else:
    print(c,"Thrid Number is largest")