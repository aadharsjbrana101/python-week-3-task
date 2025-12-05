#16

from random import *

price = randrange(40000,500000)
print(price)

if price>100000 :
    print(f'road tax is 15% so rs {price*15/100} is tax')
elif 50000< price <=100000:
    print(f'road tax is 10% so rs {price*10/100} is tax')
elif(price<50000):
    print(f'road tax is 5% so rs {price*5/100} is tax')
