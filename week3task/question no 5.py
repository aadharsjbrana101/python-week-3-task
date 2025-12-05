#5

from random import *

usage = randint(1,500)
print(f'{usage} is the usage unit')
if usage<100:
    print(f'it cost 5 per unit which is rs{usage*5}')
elif(100<=usage<=300):
    cost = 100*5
    print(f'it cost 5 per unit for 100 unit and rest is 8 per unit which is rs {((usage-100)*8)+cost}')
elif(usage>300):
        cost = 100*5+200*8
        print(f'it cost 5 per unit for 100 unit, 8 rs for 200 and rest is 10 which is {((usage-300)*10)+cost}')
