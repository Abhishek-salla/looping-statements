attempt = 1

while attempt <= 3:
    username = input("Username: ")
    password = input("Password: ")

    if username == "admin" and password == "1234":
        print("Login Successful")
        break
    else:
        print("Invalid Credentials")
        attempt += 1

if attempt > 3:
    print("Account Locked")