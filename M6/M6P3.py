principal = float(input("Enter the principal amount: "))
years = int(input("Enter the years to maturity: "))

if principal > 100000 and years == 5:
    rate = 0.06
elif principal >= 50000 and principal <= 100000 and years == 10:
    rate = 0.05
elif principal >= 50000 and principal <= 100000 and years == 5:
    rate = 0.04
else:
    rate = 0.02

interest = principal * rate

print("Principal:".ljust(20), f"{principal:.2f}".rjust(15))
print("Interest rate (%):".ljust(20), f"{rate * 100:.2f}".rjust(15))
print("First year interest:".ljust(20), f"{interest:.2f}".rjust(15))
