#14

earth_weight = float(input("Enter your weight on Earth: "))
planet = int(input("Enter planet number (1-7): "))

if planet == 1:
    print(f'your weight in mercury is {earth_weight * 0.38}')
elif planet == 2:
    print(f'your weight in venus is {earth_weight * 0.91}')
elif planet == 3:
    print(f'your weight in mars is {earth_weight * 0.38}')
elif planet == 4:
    print(f'your weight in Jupiter is {earth_weight * 2.53}')
elif planet == 5:
    print(f'your weight in saturn is {earth_weight * 1.07}')
elif planet == 6:
    print(f'your weight in uranus is {earth_weight * 0.89}')
elif planet == 7:
    print(f'your weight in neptune is {earth_weight * 1.14}')
else:
    print("Invalid planet number")