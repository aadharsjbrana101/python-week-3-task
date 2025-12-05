#15

num1 = float(input('enter marks of 1st subject : '))
num2 = float(input('enter marks of 2nd subject : '))
num3 = float(input('enter marks of 3rd subject : '))
num4 = float(input('enter marks of 4th subject : '))

marks = num1+num2+num3+num4
if 0>marks>100:
    print('mark is invalid')
elif(90<=marks<=100):
    print('Grade is A+')
elif(80<=marks<=89):
    print('Grade is A')
elif(70<=marks<=79):
    print('Grade is B+')
elif(60<=marks<=69):
    print('Grade is B')
elif(50<=marks<=59):
    print('Grade is C+')
elif(40<=marks<=49):
    print('Grade is c')
else:
    print('grade is fail')