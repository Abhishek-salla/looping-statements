a = int(input("First: "))
b = int(input("Second: "))
c = int(input("Third: "))

if (a > b and a < c) or (a < b and a > c):
    print("Second Largest:", a)
elif (b > a and b < c) or (b < a and b > c):
    print("Second Largest:", b)
else:
    print("Second Largest:", c)