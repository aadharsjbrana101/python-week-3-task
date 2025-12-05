#9

num1=float(input('enter a number : '))

if(num1>0):
    print('its positive')
    if(num1%2==0):
        print('number is even')
    else:
        print('number is odd')
elif(num1<0):
    print('its negative')
else:
    print('its zero')