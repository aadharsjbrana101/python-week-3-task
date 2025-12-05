#6

print('answer with only rock or paper or scissor')
error = 'enter proper word as per given in above'
player1 = input('player1 enter your move : ')
player2 = input('player2 enter your move : ')

if player1 == 'rock':
    if(player2 == 'rock'):
        print('it is tie')
    elif(player2 == 'scissor'):
        print('player1 is winner.')
    elif(player2 == 'paper'):
        print('player2 is winner.')
    else:
        print(error)
elif player1 == 'paper':
    if(player2 == 'paper'):
        print('it is tie')
    elif(player2 == 'scissor'):
        print('player2 is winner.')
    elif(player2 == 'rock'):
        print('player1 is winner.')
    else:
        print(error)
elif player1 == 'scissor':
    if(player2 == 'scissor'):
        print('it is tie')
    elif(player2 == 'paper'):
        print('player1 is winner.')
    elif(player2 == 'rock'):
        print('player2 is winner.')
    else:
        print(error)
else:
    print(error)