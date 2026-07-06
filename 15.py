salary = float(input("Enter salary: "))

if salary < 250000:
    print("No Tax")
elif salary <= 500000:
    print("Tax: 5%")
elif salary <= 1000000:
    print("Tax: 20%")
else:
    print("Tax: 30%")