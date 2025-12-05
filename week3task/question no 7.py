#7

a = int(input('enter the total student number of class a : '))
b = int(input('enter the total student number of class b : '))
c = int(input('enter the total student number of class c : '))

desks_a = (a + 1) // 2
desks_b = (b + 1) // 2
desks_c = (c + 1) // 2

total_desks = desks_a + desks_b + desks_c

print(f"We need total of {total_desks} desks")