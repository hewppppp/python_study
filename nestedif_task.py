amount = float(input('Enter amount:'))
account = input('Enter account type:').capitalize()

if account == 'Standard':
    if amount > 500 :
        print('Transaction exceeds the limit for Standard accounts')
elif account == 'Premium':
    if amount > 1000 :
        print('Transaction exceeds the limit for Premium accounts')
    else:
        print('Transaction approved')
else: 
    print('Wrong account type')
    