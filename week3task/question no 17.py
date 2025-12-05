#17

from random import *

time = randint(1,15)
print(time)

if time>10 :
    print('bonus is 10%')
elif 6<=time<=10:
    print('bonus is 8%')
elif time<6:
    print('bonus is 5%')