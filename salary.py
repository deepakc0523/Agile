
basic = float(input("Enter Basic Salary: "))


hra = 0.20 * basic     
da = 0.10 * basic       
gross = basic + hra + da
tax = 0.05 * gross      
net_salary = gross - tax

print("\nBasic Salary :", basic)
print("HRA (20%)     :", hra)
print("DA (10%)      :", da)
print("Tax (5%)      :", tax)
print("Net Salary    :", net_salary)
