last_name = input("Enter the employee last name: ")
salary = float(input("Enter the salary: "))
job_level = int(input("Enter the job level: "))

if job_level >= 10:
    bonus_rate = 0.25
elif job_level >= 5:
    bonus_rate = 0.20
else:
    bonus_rate = 0.10

bonus = salary * bonus_rate

print("Last name:".ljust(20), last_name.rjust(15))
print("Bonus:".ljust(20), f"{bonus:.2f}".rjust(15))
