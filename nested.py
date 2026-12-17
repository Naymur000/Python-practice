username = input("Enter username: ")
password = int(input("Enter password: "))

if username == "admin" and password == 123:
    print("Success")
elif username != "admin":
    print("Wrong Username")
else:
    print("Wrong password")

