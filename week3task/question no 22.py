#22

print("Welcome to the Magic Forest")

choice1 = input("Do you want to go 'north' or 'south'? : ").lower()
if choice1 == "south":
    print("Game Over")
elif choice1 == "north":
    choice2 = input("Do you want to 'cross the river' or 'follow the path'? : ").lower()
    if choice2 == "cross the river":
        print("Game Over")
    elif choice2 == "follow the path":
        choice3 = input("Choose 'fairy', 'ogre', or 'elf': ").lower()
        if choice3 == "elf":
            print("You Win")
        elif choice3 == "fairy" or choice3 == "ogre":
            print("Game Over")
        else:
            print("Invalid choice")
    else:
        print("Invalid choice")
else:
    print("Invalid choice")