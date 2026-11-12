#loan.py

loan_amt = float(input("Enter Loan Amount : ")) #target #1
years = int(input("Enter Years to Pay : ")) #loan application

month = years * 12
remaining_bal = loan_amt
principal = loan_amt / month
total = 0

#for loop
print("|MONTH \t|\tPAYMENT\t\t|\tINTEREST\t|\tPRINCIPAL\t|\tBALANCE\t\t|")
for count in range(1, month + 1):
    remaining_bal -= principal
    loan_interest = remaining_bal * 0.00259
    monthly_pay = loan_interest + principal
    print(f"|   {count} \t | \t {round(monthly_pay, 2)} \t\t | \t {round(loan_interest, 2)} \t | \t  {round(principal, 2)} \t | \t  {round(remaining_bal, 2)} \t\t |")


