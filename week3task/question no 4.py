#4

age = int(input('enter a number : '))

if age>12:
    print('ticket is free')
elif age>=12 and age<=60:
    membership_card = (input('do you have membeship card ? : '))
    if membership_card=='yes':
        price=150
    else:
        price=200
        print(price)
else:
    price=100
    print(price)