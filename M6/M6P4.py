tickets = int(input("Enter the number of tickets: "))

if tickets >= 25:
    price = 50
elif tickets >= 10:
    price = 60
elif tickets >= 5:
    price = 70
else:
    price = 75

total_cost = tickets * price

print("Number of tickets:".ljust(20), str(tickets).rjust(15))
print("Price per ticket:".ljust(20), f"{price:.2f}".rjust(15))
print("Total cost:".ljust(20), f"{total_cost:.2f}".rjust(15))
