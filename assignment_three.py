def atm_pin_withdraw():
    correct_pin = 1122
    balance = 5000

    entered_pin = int(input("Enter your PIN number: "))

    if entered_pin == correct_pin:
        withdraw_amount = float(input("Enter withdraw amount: "))
        if withdraw_amount > 0 and withdraw_amount <= balance:
            balance = balance - withdraw_amount
            print("Withdrawal successful. Updated balance:", balance)
        else:
            print("Invalid amount or insufficient balance.")
    else:
        print("Incorrect PIN number.")

def find_biggest_of_three():
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))
    num3 = int(input("Enter third number: "))

    if num1 >= num2 and num1 >= num3:
        print("Biggest number is:", num1)
    elif num2 >= num1 and num2 >= num3:
        print("Biggest number is:", num2)
    else:
        print("Biggest number is:", num3)

def check_electricity_category():
    units = int(input("Enter electricity units consumed: "))

    if units >= 0 and units <= 100:
        print("Low Consumption")
    elif units >= 101 and units <= 200:
        print("Moderate Consumption")
    elif units >= 201 and units <= 300:
        print("High Consumption")
    elif units >= 301 and units <= 500:
        print("Very High Consumption")
    elif units > 500:
        print("Excessive Consumption")
    else:
        print("Invalid units entered.")

def traffic_signal():
    color = input("Enter traffic signal color: ").strip().lower()

    if color == "red":
        print("Stop")
    elif color == "yellow":
        print("Wait")
    elif color == "green":
        print("Go")
    else:
        print("Invalid Signal")

def calculate_employee_bonus():
    basic_salary = float(input("Enter employee basic salary: "))
    attendance = float(input("Enter attendance percentage: "))
    experience = float(input("Enter years of experience: "))

    attendance_bonus = 0.0
    experience_bonus = 0.0

    # Independent if checks for attendance bonus
    if attendance >= 95:
        attendance_bonus = basic_salary * 0.10
    elif attendance >= 85 and attendance <= 94:
        attendance_bonus = basic_salary * 0.05

    # Independent if check for experience bonus
    if experience > 5:
        experience_bonus = basic_salary * 0.05

    total_bonus = attendance_bonus + experience_bonus
    final_salary = basic_salary + total_bonus

    print("Attendance Bonus:", attendance_bonus)
    print("Experience Bonus:", experience_bonus)
    print("Total Bonus:", total_bonus)
    print("Final Salary:", final_salary)

def calculate_movie_ticket_bill():
    num_tickets = int(input("Enter number of tickets: "))
    ticket_price = float(input("Enter ticket price: "))
    is_premium = input("Are you a premium member? (yes/no): ").strip().lower()
    is_weekend = input("Is it a weekend? (yes/no): ").strip().lower()

    base_amount = num_tickets * ticket_price
    discount = 0.0

    if num_tickets >= 5:
        discount = discount + (base_amount * 0.10)

    if is_premium == "yes":
        discount = discount + (base_amount * 0.05)

    weekend_charge = 0.0
    if is_weekend == "yes":
        weekend_charge = num_tickets * 30

    final_amount = base_amount - discount + weekend_charge
    print("Final Ticket Amount:", final_amount)

def check_job_recruitment():
    age = int(input("Enter candidate age: "))

    if age >= 21 and age <= 35:
        qualification = input("Enter qualification (B.Tech / MCA): ").strip().lower()
        if qualification == "b.tech" or qualification == "mca":
            experience = float(input("Enter years of experience: "))
            if experience >= 2:
                print("Eligible for Job")
            else:
                print("Not Eligible for Job")
        else:
            print("Not Eligible for Job")
    else:
        print("Not Eligible for Job")

if __name__ == '__main__':
    #find_biggest_of_three()
    #check_electricity_category()
    #traffic_signal()
    #calculate_employee_bonus()
    #calculate_movie_ticket_bill()
    check_job_recruitment()