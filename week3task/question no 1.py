#1
num1 = float(input('enter 1st number : '))
num2 = float(input('enter 2nd number : '))
num3 = float(input('enter 3rd number : '))


if num1<num3 and num2<num3:
    print(f'{num3} is largest.')
elif num2<num1 and num3<num1:
    print(f'{num1} is largest.')
else:
    print(f'{num2} is largest.')
