def count_element_in_list():
    a = [10, 20, 30, 15, 8, 18,20,30,20]
    input_num = int(input("Enter a number to count in the list: "))
    count = 0
    for num in a:
        if num == input_num:
            count += 1
    print(f"{input_num} appears {count} times in the list.")

#count_element_in_list()

def collect_even_numbers():
    a = [10, 8, 5, 18, 15]
    b = [7, 12, 20, 25, 3]
    even_numbers = []
    for num in a + b:
        if num %2 ==0:
            even_numbers.append(num)
    print(f"Even numbers in both lists: {even_numbers}")

#collect_even_numbers()

def merge_list_without_duplicates():
    a = [10,  8,  5,  8, 15]
    b = [7, 12, 8, 25, 7]
    merged_list = []
    for num in a +b:
        if num not in merged_list:
            merged_list.append(num)
    print(f"Merged list without duplicates: {merged_list}")

#merge_list_without_duplicates()

def merge_list_without_duplicates_with_sets():
    a = [10, 8, 5, 8, 15]
    b = [7, 12, 8, 25, 7]
    merged_list = list(set(a +b))
    print(f"Merged list without duplicates: {merged_list}")

#merge_list_without_duplicates_with_sets()

def shopping_cart():
    cart = ["Laptop", "Mouse", "Keyboard", "Headphones", "Monitor"]
    print(f"Items in the shopping cart: {cart}")
    new_product = input("\nEnter a product to add to the cart: ")
    cart.append(new_product)
    print(f"new product added to the cart: {cart}")
    remove_product = input("\nEnter a product to remove from the cart: ")
    if remove_product in cart:
        cart.remove(remove_product)
        print(f"Product removed from the cart: {cart}")
    else:
        print(f"Product not found in the cart: {cart}")
    check_product = input("\nEnter a product to check if it's in the cart: ")
    if check_product in cart:
        print(f"{check_product} is in the cart.")
    else:
        print(f"{check_product} is not in the cart.")
    print(f'final items in the cart: {cart}')

#shopping_cart()

def employee_salary_management():
    salaries = [35000, 42000, 50000, 28000, 60000, 45000]
    print("Original Salaries:", salaries)
    for i in range(len(salaries)):
        salaries[i] = round(salaries[i] * 1.10, 2)
    print("Updated Salaries (after 10% increase):", salaries)
    highest_salary = max(salaries)
    print(f"Highest Salary: {highest_salary}")

#employee_salary_management()

def movie_ticket_booking_system():
    available_seats = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    print("Initially Available Seats:", available_seats)
    book_seat = int(input("\nEnter the seat number you want to book (1-10): "))
    if book_seat in available_seats:
        available_seats.remove(book_seat)
        print(f"Seat {book_seat} booked successfully!")
    else:
        print(f"Seat {book_seat} is already booked or invalid.")

    print("Remaining Available Seats:", available_seats)

    check_seat = int(input("\nEnter a seat number to check availability: "))
    if check_seat in available_seats:
        print(f"Seat {check_seat} is available.")
    else:
        print(f"Seat {check_seat} is NOT available.")

#movie_ticket_booking_system()

def employee_attendance_system():
    attendance = ['P','P','P','P','P','P','P']
    present_days = attendance.count('P')
    absent_days = attendance.count('A')
    attendance_percentage = (present_days / 7) * 100
    print(f"Total Present Days: {present_days}")
    print(f"Total Absent Days: {absent_days}")
    print(f"Attendance Percentage: {attendance_percentage:.2f}%")
    if attendance_percentage >= 95:
        print("Bonus Eligibility: Eligible for monthly attendance bonus.")
    else:
     print("Bonus Eligibility: NOT eligible for monthly attendance bonus.")

employee_attendance_system()