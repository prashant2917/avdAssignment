def railway_ticket_fare_calculation():

    print("\n--- Railway Ticket Fare Calculation ---")
    age = int(input("Enter passenger age: "))
    distance = float(input("Enter ticket distance (in km): "))
    travel_class = input("Enter travel class (Sleeper/AC): ").strip().lower()
    booking_type = input("Enter booking type (Normal/Tatkal): ").strip().lower()

    if travel_class == "sleeper":
        rate_per_km = 2
    elif travel_class == "ac":
        rate_per_km = 4
    else:
        print("Invalid travel class. Please enter Sleeper or AC.")
        return

    base_fare = distance * rate_per_km
    age_discount = 0.0
    tatkal_charge = 0.0

    if age < 5:
        age_discount = base_fare
        fare_after_discount = 0.0
        tatkal_charge = 0.0
    else:
        if 5 <= age <= 12:
            age_discount = base_fare * 0.50
        elif age >= 60:
            age_discount = base_fare * 0.40
        else:
            age_discount = 0.0

        fare_after_discount = base_fare - age_discount

        if booking_type == "tatkal":
            tatkal_charge = fare_after_discount * 0.20
        elif booking_type == "normal":
            tatkal_charge = 0.0
        else:
            print("Invalid booking type. Please enter Normal or Tatkal.")
            return

    final_fare = fare_after_discount + tatkal_charge

    print(f"Base fare: ₹{base_fare}")
    print(f"Age discount: ₹{age_discount}")
    print(f"Tatkal charge: ₹{tatkal_charge}")
    print(f"Final ticket fare: ₹{final_fare}")


railway_ticket_fare_calculation()


def insurance_claim_approval():
    print("\n--- Insurance Claim Approval ---")
    policy_amount = float(input("Enter policy amount (₹): "))
    active_years = float(input("Enter number of years policy has been active: "))
    damage_amount = float(input("Enter accident damage amount (₹): "))
    premium_status = input("Enter premium payment status (Paid/Unpaid): ").strip().lower()

    policy_eligibility = "Not Eligible"
    claim_eligibility = "Not Eligible"
    processing_deduction = 0.0
    approved_claim_amount = 0.0

    if active_years >= 1:
        if premium_status == "paid":
            policy_eligibility = "Eligible"
            if damage_amount <= policy_amount:
                claim_eligibility = "Eligible"
                if damage_amount > 100000:
                    processing_deduction = damage_amount * 0.05
                approved_claim_amount = damage_amount - processing_deduction
            else:
                claim_eligibility = "Not Eligible (Damage exceeds policy amount)"
        else:
            policy_eligibility = "Not Eligible (Premium is Unpaid)"
    else:
        policy_eligibility = "Not Eligible (Policy active for less than 1 year)"

    print(f"Policy eligibility: {policy_eligibility}")
    print(f"Claim eligibility: {claim_eligibility}")
    print(f"Processing deduction: ₹{processing_deduction}")
    print(f"Approved claim amount: ₹{approved_claim_amount}")


insurance_claim_approval()


def employee_leave_salary_deduction():
    print("\n--- Company Employee Leave Salary Deduction ---")
    basic_salary = float(input("Enter basic monthly salary (₹): "))
    total_working_days = int(input("Enter total working days: "))
    leave_days = int(input("Enter number of leave days: "))
    paid_leaves_available = int(input("Enter number of paid leaves available: "))

    if total_working_days <= 0:
        print("Total working days must be greater than 0.")
        return

    salary_per_day = basic_salary / total_working_days
    paid_leaves_used = 0
    unpaid_leaves = 0
    leave_deduction = 0.0

    if leave_days <= paid_leaves_available:
        paid_leaves_used = leave_days
        unpaid_leaves = 0
        leave_deduction = 0.0
    else:
        paid_leaves_used = paid_leaves_available
        unpaid_leaves = leave_days - paid_leaves_available
        leave_deduction = unpaid_leaves * salary_per_day
        if unpaid_leaves > 5:
            leave_deduction += basic_salary * 0.02

    final_salary = basic_salary - leave_deduction

    print(f"Salary per day: ₹{salary_per_day}")
    print(f"Paid leaves: {paid_leaves_used}")
    print(f"Unpaid leaves: {unpaid_leaves}")
    print(f"Leave deduction: ₹{leave_deduction}")
    print(f"Final salary: ₹{final_salary}")

employee_leave_salary_deduction()


def atm_cash_withdrawal():
    """Task 4: ATM Cash Withdrawal"""
    print("\n--- ATM Cash Withdrawal ---")
    account_balance = float(input("Enter account balance (₹): "))
    withdrawal_amount = float(input("Enter withdrawal amount (₹): "))
    atm_type = input("Enter ATM transaction type (Own Bank/Other Bank): ").strip().lower()

    transaction_charge = 0.0
    additional_charge = 0.0
    remaining_balance = account_balance
    status = "Failed"

    if withdrawal_amount > 0 and withdrawal_amount % 100 == 0:
        if withdrawal_amount <= account_balance:
            if atm_type == "other bank":
                transaction_charge = 25.0
            elif atm_type == "own bank":
                transaction_charge = 0.0
            else:
                print("Invalid ATM transaction type. Please enter Own Bank or Other Bank.")
                return

            if withdrawal_amount > 20000:
                additional_charge = 50.0

            total_deduction = withdrawal_amount + transaction_charge + additional_charge
            projected_balance = account_balance - total_deduction

            if projected_balance >= 1000:
                remaining_balance = projected_balance
                status = "Success"
            else:
                status = "Failed (Minimum balance of ₹1,000 must be maintained after withdrawal and charges)"
        else:
            status = "Failed (Withdrawal amount exceeds account balance)"
    else:
        status = "Failed (Withdrawal amount must be a positive multiple of ₹100)"

    print(f"Withdrawal amount: ₹{withdrawal_amount}")
    print(f"Transaction charge: ₹{transaction_charge}")
    print(f"Additional charge: ₹{additional_charge}")
    print(f"Remaining balance: ₹{remaining_balance}")
    print(f"Transaction status: {status}")


atm_cash_withdrawal()
