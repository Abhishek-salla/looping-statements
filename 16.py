a = int(input("First: "))
b = int(input("Second: "))
c = int(input("Third: "))

if a > b:
    if a > c:
        print(a, "is largest")
    else:
        print(c, "is largest")
else:
    if b > c:
        print(b, "is largest")
    else:
        print(c, "is largest")