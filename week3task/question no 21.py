#21
balance = 50000
pin = 123

print('card is vallid : ')
enter_pin= int(input('enter pin : '))

if pin == 123:
    print('(1) withdraw\n(2) check balance\n(3) exit')

    wants = int(input('press number what you want to do : '))
    if wants == 1 :
        withdraw = float(input('how much you want to with draw : '))
        if(withdraw <= balance):
            print(f'heres yours your money and your balance is {balance - withdraw}')
        else:
            print('you don\'t have enough balance')
    if wants == 2 :
        print(f'your balance is {balance}')
    if wants == 3 :
        print('thanks for visiting')
else:
    print('pin is invalid')