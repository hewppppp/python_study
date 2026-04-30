num1 = input("Enter first number: ")
num1= int(num1)
num2 = input("Enter second number: ")
num2 =int(num2)
num3 = input("Enter third number: ")
num3 =int(num3)
if num1 > num2 and num1 > num3:
    largest = num1
elif num2 > num1 and num2 > num3:
    largest = num2
else:
    largest = num3

print("The largest number is:", largest)

num1 = input("Enter first number: ")
num1= int(num1)
num2 = input("Enter second number: ")
num2 =int(num2)
num3 = input("Enter third number: ")
num3 =int(num3)
num4 = input("Enter fourth number:")
num4 =int(num4)
if num1 > num2 and num1 > num3 and num1 > num4:
    print(num1)
elif num2 > num1 and num2 > num3 and num2 > num4:
    print(num2)
elif num3 > num1 and num3 > num2 and num3 > num4:
    print(num3)
else:
    print(num4)

balance = input('Enter Balance:')
balance = float(balance)
if balance < 100:
    print('Insufficient Funds')
elif balance > 100 and balance < 1000 :
    print('Moderate Balance')
else:
    print('High Balance')

x= 24
y= 123

num1 = input("Enter first number: ")
num1= int(num1)
if num1 > 10:
    print('Small')
elif num1 > 10 and num1 < 50:
    print('Medium')
else:
    print('Largest')

email = input('Enter Email Address:')
password = input('Enter Password:')

if email == "admin@gmail.com" and password == "admin123":
    print('Access Granted')
else:
    print('Access Denied')


