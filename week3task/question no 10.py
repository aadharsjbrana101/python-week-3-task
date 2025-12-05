#10
num1 = float(input('enter 1st number : '))
num2 = float(input('enter 2nd number : '))

if num1 == num2 :
    if(num1>0):
        print('its positive')
    elif(num1<0):
        print('its negative')
    else:
        print('its zero')
elif num1>num2:
    print('num1 is greater')
else:
    print('num2 is greater')