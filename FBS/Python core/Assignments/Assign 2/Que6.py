# Input basic salary
basic = float(input("Enter basic salary of employee: "))

# Calculate allowances
da = 0.10 * basic
ta = 0.12 * basic
hra = 0.15 * basic

# Calculate total salary
total_salary = basic + da + ta + hra

# Display result
print("DA:", da)
print("TA:", ta)
print("HRA:", hra)
print("Total Salary of Employee:", total_salary)
