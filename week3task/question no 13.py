#13

total = float(input("Enter total amount: "))
member = input("Are you a member? (yes/no): ")

if total > 1000 and member == 'yes':
    discount = 2/10
elif total > 1000 and member == 'no':
    discount = 1/10     
else:
    discount = 0     

total_price = total - (total * discount)

print(f"Final amount to pay: Rs {total_price}")