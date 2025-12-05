#8

lift = 5
floor = int(input('enter a floor number to move lift : '))
if(0<=floor<lift):
    print('lift will go down')
elif(floor>lift):
    print('lift will go up')
else:
    print('enter proper number ')