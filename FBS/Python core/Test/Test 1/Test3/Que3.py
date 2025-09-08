n = int(input("Enter number of employees: "))
total_all = 0

for i in range(n):
    basic = float(input(f"Enter basic salary of employee {i+1}: "))
    
    if basic < 20000:
        da = basic * 0.10
        ta = basic * 0.12
        hra = basic * 0.15
    else:
        da = basic * 0.15
        ta = basic * 0.18
        hra = basic * 0.20
    
    total = basic + da + ta + hra
    print(f"Total salary of employee {i+1} = {total}")
    
    total_all += total

print("Total salary of all employees =", total_all)
