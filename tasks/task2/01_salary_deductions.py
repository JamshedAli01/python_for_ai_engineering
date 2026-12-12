# Q.1: Write a program that will give you in hand monthly salary after deduction on CTC - HRA(10%), DA(5%),
# PF(3%) and taxes deduction as below:
# Salary(Lakhs) : Tax(%)
# Below 5 : 0%
# 5-10 : 10%
# 10-20 : 20%
# Above 20 : 30%
ctc = float(input("Enter total cost to company (in lakhs): "))
while ctc < 0:
    print("CTC can't be negative! Enter the right salary: ", end="")
    ctc = float(input())

hra = ctc * 0.10
da = ctc * 0.05
pf = ctc * 0.03

if ctc < 5:
    tax = ctc * 0.00
elif ctc < 10:
    tax = ctc * 0.10
elif ctc < 20:
    tax = ctc * 0.20
else:
    tax = ctc * 0.30

monthly_salary = (ctc - hra - da - pf - tax) / 12
print(f"The salary after deduction is {monthly_salary:.3f} lakh(s).")
