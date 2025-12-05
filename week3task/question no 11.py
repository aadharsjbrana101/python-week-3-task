#11

num = float(input('enter a number : '))

if(num%3==0 and num%5==0):
    print('fizz buzz')
elif(num%3==0 and num%5!=0):
    print('fizz')
elif(num%3!=0 and num%5==0):
    print('buzz')
else:
    print(num)