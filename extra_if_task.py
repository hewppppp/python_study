email = input('Enter email address:')
password = input('Enter password:')
if email == "admin@gmail.com" and password == "Admin@123":
    print('Access Granted')
elif email == "admin@gmail.com":
    print('Wrong Password')
else:
    print('Email does not exist')

email = input('Enter email address:')
if "@" in email and "." in email :
    if email == "admin@gmail.com":
        print("Gmail account")
    else:
        print("other email provider")
else:
    print("Invalid Email")

password = input('Enter password:')
