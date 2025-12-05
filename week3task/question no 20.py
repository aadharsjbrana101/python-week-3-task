#20

age = int(input('enter your age : '))

if 18<=age<30:
    gender = input('enter your gender (Male/Female): ').lower()
    days = int(input('enter your worked : '))

    if gender[0] == 'm':
        wage = 700
        print(f'your work days wage is 700 so you\'ll get {wage*days}')
    elif gender[0] == 'f':
        wage = 750
        print(f'your work days wage is 750 so you\'ll get {wage*days}')
    else:
        print('enter male or female')
elif 30<=age<=40:
    gender = input('enter your gender (Male/Female): ').lower()
    days = int(input('enter your worked : '))

    if gender[0] == 'm':
        wage = 800
        print(f'your work days wage is 800 so you\'ll get {wage*days}')
    elif gender[0] == 'f':
        wage = 850
        print(f'your work days wage is 850 so you\'ll get {wage*days}')
    else:
        print('enter male or female')

else:
    print('enter your age properly')