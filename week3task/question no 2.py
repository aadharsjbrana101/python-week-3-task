#2

number = int(input('enter the month number (1 to 12) : '))

# if month == 1:
#     print('january')
# elif month == 2:
#     print('january')

month  = ['january', 'feburary', 'march', 'april', 'may', 'june', 'july', 'august', 'september', 'octuber', 'november', 'december' ]

print(len(month))
if 0<number<13:
    print(month[number-1])
else:
    print('enter in range of 1 to 12')

#using module 

# import random
# import random as rd
# from random import *
# from random import randint

# result=randint(1,)
# print(result)

