age = int(input("Enter age: "))

if age < 12:
    print("Child Ticket")
elif age > 60:
    print("Senior Citizen Ticket")
else:
    print("Adult Ticket")