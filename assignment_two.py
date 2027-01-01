def find_biggest_number():
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
    if num1 > num2:
        print("Biggest number is:", num1)
    elif num2 > num1:
        print("Biggest number is:", num2)
    else:
        print("Both numbers are equal")
find_biggest_number()
def validate_user():
    username = input("Enter username: ")
    password = input("Enter password: ")

    if username == "Venkat" and password == "avd":
        print("Valid user")
    else:
        print("Invalid user")
validate_user()

def withdraw_from_account():
    balance = 10000
    withdraw_amount = float(input("Enter withdraw amount: "))

    if withdraw_amount > 0 and withdraw_amount <= balance:
        balance = balance - withdraw_amount
        print("Balance updated successfully. Remaining balance:", balance)
    else:
        print("Sorry…! You have low Funds")
withdraw_from_account()
def check_temperature():
    temp = float(input("Enter temperature in degrees: "))

    if temp > 35:
        print("Hot day")
    else:
        print("Normal day")
check_temperature()
def check_divisible_by_3_and_5():
    num = int(input("Enter a number: "))

    if num % 3 == 0 and num % 5 == 0:
        print(num, "is divisible by both 3 and 5")
    else:
        print(num, "is not divisible by both 3 and 5")
check_divisible_by_3_and_5()
def calculate_travel_cost():
    kms = float(input("Enter distance in kms: "))

    if kms <= 10:
        bill = kms * 12
    else:
        bill = kms * 8

    print("Travel Bill Amount: Rs", bill)
calculate_travel_cost()
def check_subject_marks():
    marks = float(input("Enter subject marks: "))

    if marks < 0 or marks > 100:
        print("Invalid Marks")
check_subject_marks()
def calculate_pizza_bill():
    pizza_cost = float(input("Enter pizza cost: "))
    qty = int(input("Enter quantity: "))
    bill_amount = pizza_cost * qty

    if bill_amount >= 5000:
        discount = bill_amount * 0.20
        final_bill = bill_amount - discount
        print("Bill Amount:", bill_amount)
        print("Discount (20%):", discount)
        print("Final Bill Amount:", final_bill)
    else:
        print("Final Bill Amount:", bill_amount)
calculate_pizza_bill()
def calculate_employee_salary():
    annual_salary = float(input("Enter employee annual salary: "))
    monthly_salary = annual_salary / 12

    if monthly_salary >= 50000:
        tax = monthly_salary * 0.12
        final_monthly_salary = monthly_salary - tax
        print("Tax (12%):", tax)
        print("Monthly Salary after tax:", final_monthly_salary)
    else:
        print("No tax applied.")
        print("Monthly Salary:", monthly_salary)
calculate_employee_salary()
def calculate_redbus_bill():
    ticket_cost = float(input("Enter ticket cost: "))
    num_tickets = int(input("Enter number of tickets: "))
    bill_amount = ticket_cost * num_tickets

    coupon = input("Enter coupon code: ")
    if coupon == "SAVE20":
        discount = bill_amount * 0.20
        final_bill = bill_amount - discount
        print("Discount applied (20%):", discount)
        print("Final Bill Amount:", final_bill)
    else:
        print("No discount applied.")
        print("Final Bill Amount:", bill_amount)
calculate_redbus_bill()
def check_job_eligibility():
    age = int(input("Enter your age: "))

    if age >= 18 and age <= 25:
        print("You are eligible to apply this job offer")
    else:
        print("Sorry..! Low age to apply this Job")
check_job_eligibility()
def check_scholarship_eligibility():
    name = input("Enter Student Name: ")
    percentage = float(input("Enter Percentage: "))
    income = float(input("Enter Family Annual Income: "))
    attendance = float(input("Enter Attendance: "))

    if percentage >= 85 and income < 300000 and attendance >= 90:
        print(name, "Eligible for Scholarship")
    else:
        print(name, "Not Eligible")
check_scholarship_eligibility()
def atm_withdrawal_system():
    balance = float(input("Enter account balance: "))
    withdraw_amount = float(input("Enter withdrawal amount: "))

    if (balance - withdraw_amount) < 1000:
        print("Maintain Minimum Balance")
    else:
        balance = balance - withdraw_amount
        print("Withdrawal successful. Balance amount after withdraw:", balance)

atm_withdrawal_system()