#19
age = int(input('enter your age : '))

if age>=18:
    degree = input('do you have degree (yes/no) : ')
    if degree == 'yes':
        experience = int(input('any work exprience? say in time : '))
        if experience > 3:
            print('highly egligible')
        elif(1<=experience<=3):
            print('eligible')
        else:
            print('under review')
        
    elif degree == 'no':
        print('degree is needed')
    else:
        print('enter yes or no')
else:
    print('your age is not egible')