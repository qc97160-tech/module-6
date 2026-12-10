# M6P1 - Widget pricing

# Input
quantity = int(input("Enter the quantity of widgets: "))

# Process
if quantity > 10000:
    price = 10
elif quantity >= 5000:
    price = 20
else:
    price = 30

extended_price = quantity * price
tax = extended_price * 0.07
total = extended_price + tax

# Output
print("Extended price:".ljust(20), f"{extended_price:.2f}".rjust(15))
print("Tax amount:".ljust(20), f"{tax:.2f}".rjust(15))
print("Total:".ljust(20), f"{total:.2f}".rjust(15))
