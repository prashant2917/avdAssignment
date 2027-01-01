def print_full_name():
     first_name = "AVD"
     last_name = "Group"
     print(f'Hello {first_name} {last_name}')
print_full_name()
def sum_of_floating_points():
    a=5.6
    b=10.5
    total=a+b
    print(f"sum is {total}")
sum_of_floating_points()
def subtraction_of_floating_points():
    a=20
    b=2.5
    total=a-b
    print(f"sum is {total}")
subtraction_of_floating_points()
def laxmi_pizza_order():
    pizza_cost = 345.60
    quantity = 3
    service_charge = 20
    tip = 30
    total_pizza_cost = pizza_cost * quantity
    total_sum = total_pizza_cost + service_charge+ tip
    print("total pizza cost is ", total_sum)
laxmi_pizza_order()
def calculate_simple_interest():
    principal = 5000
    rate_of_interest = 7.5
    no_of_years = 5
    simple_interest = (principal * rate_of_interest * no_of_years)/100
    print(f"simple_interest is {simple_interest}")
    total_amount = principal + simple_interest
    print(f"total amount is {total_amount}")
calculate_simple_interest()
def swap_two_numbers():
    a=5
    b=3
    print(f"original number is a = {a} b= {b}")
    a,b=b,a
    print(f"number after swap is a= {a} b= {b}")
swap_two_numbers()
def calculate_distance():
    initial_distance = 11236
    final_distance = 11494
    distance = final_distance - initial_distance
    print(f"distance is {distance}")
calculate_distance()
def calculate_contribution():
    manchurian_cost = 220
    biryani_cost = 360
    friends = 3
    tip = 20
    total_bill = (manchurian_cost *3) + (biryani_cost * 2) + tip
    print(f"total bill is {total_bill}")
    contribution = total_bill / friends
    print(f"contribution per person is {contribution}")
calculate_contribution()
def calculate_milk_bill():
    actual_bill = 930.0
    days_in_march = 31
    leaves = 4
    cost_per_day = actual_bill / days_in_march
    delivered_days = days_in_march - leaves
    final_bill = cost_per_day * delivered_days
    print(f"Cost per day: {cost_per_day}")
    print(f"Days milk delivered: {delivered_days}")
    print(f"Laxmi's March milk bill: ₹{final_bill}")
calculate_milk_bill()
def calculate_profit() :
    cost_price, selling_price = 1150,1680
    profit = selling_price - cost_price
    print(f"profit is {profit}")
calculate_profit()
def calculate_gst_cost():
    product_cost, gst_percent = 200, 20
    gst_amount = product_cost * (gst_percent / 100)
    final_cost = product_cost + gst_amount
    print(f'final cost {final_cost}')
calculate_gst_cost()

def calculate_net_salary():
    monthly_salary, pf_percent, tax_percent = 30000,12,8
    pf_deduction = monthly_salary * (pf_percent / 100)
    tax_deduction = monthly_salary * (tax_percent / 100)
    final_salary = monthly_salary - (pf_deduction + tax_deduction)
    print(f'net salary is ', final_salary)
calculate_net_salary()

def calculate_loan_details():
    principal, years, annual_rate = 500000, 4,11.4
    interest_amount = (principal * years * annual_rate) / 100
    final_amount = principal + interest_amount
    total_months = years * 12
    emi = final_amount / total_months
    print(f"final amount is {final_amount}")
    print(f'emi is {emi}')
calculate_loan_details()
def calculate_electricity_bill():
    prev_reading = 2234
    curr_reading = 2456
    rate_per_unit = 3.46
    tax_per_unit = 0.06
    service_charge: float = 30.0
    units = curr_reading - prev_reading
    total_bill = (units * (rate_per_unit + tax_per_unit)) + service_charge
    print(f'units is {units}, total bill is  {total_bill}')
calculate_electricity_bill()
def calculate_car_rental_bill():
    start_reading = 11236
    end_reading = 11494
    rate_per_km: float = 15.0
    toll_charge: float = 200.0
    distance_km = end_reading - start_reading
    total_bill = (distance_km * rate_per_km) + toll_charge
    print(f'total distance is  {distance_km} and total bill is  {total_bill}')
calculate_car_rental_bill()
def rupees_to_dollars():
     inr_amount = float(input("Enter amount is Rupees"))
     exchange_rate = 95.0
     converted_value = round(inr_amount / exchange_rate, 2)
     print(f"converted amount is {converted_value}")
rupees_to_dollars()
def dollar_to_rupees():
     inr_amount = float(input("Enter amount is Dollar"))
     exchange_rate = 95.0
     converted_value = round(inr_amount * exchange_rate, 2)
     print(f"converted amount is {converted_value}")
dollar_to_rupees()
def calculate_salary_hike():
    annual_salary = float(input("Enter annual salary"))
    hike_percent = float(input("Enter hike percent"))
    hike_amount = annual_salary * (hike_percent / 100)
    new_annual_salary = annual_salary + hike_amount
    new_monthly_salary = new_annual_salary / 12
    print(f' new annual salary is {round(new_annual_salary, 2)} new monthly salary is  {round(new_monthly_salary, 2)}')
calculate_salary_hike()
def calculate_mango_bill():
    cost_per_kg, quantity_kg, discount_percent =  int(input("enter cost per kg")), int(input("enter quantity")),22.0
    gross_amount = cost_per_kg * quantity_kg
    discount_amount = gross_amount * (discount_percent / 100)
    mango_bill =  round(gross_amount - discount_amount, 2)
    print(f"mango bill is {mango_bill}")
calculate_mango_bill()

def km_to_meters():
    kilometers = int(input("enter kilometers"))
    meters =  kilometers * 1000
    print(f"meters is {meters}")

km_to_meters()