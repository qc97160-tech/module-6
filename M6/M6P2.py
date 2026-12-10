
part = input("Enter the part number: ")
quantity = int(input("Enter the quantity: "))


if part == "10" or part == "55":
    unit_cost = 1.00
elif part == "99":
    unit_cost = 2.00
elif part == "80" or part == "70":
    unit_cost = 3.00
else:
    unit_cost = 5.00

total_cost = quantity * unit_cost


print("Part number:".ljust(20), part.rjust(15))
print("Cost per unit:".ljust(20), f"{unit_cost:.2f}".rjust(15))
print("Total cost:".ljust(20), f"{total_cost:.2f}".rjust(15))
