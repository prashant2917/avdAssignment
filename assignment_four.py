def check_number_divisibility():
    for num in range(1, 100):
        if num % 3 ==0 and num % 5 ==0:
            print(num, "is divisible by both 3 and 5")

check_number_divisibility()

def skip_multiples_of_7():
    for num in range(1, 50):
        if num % 7 == 0:
            continue
        print(num)

skip_multiples_of_7()

def age_group_identifier():
    ages = [12,22,68,6,13,60]
    child_count, teen_count, adult_count, senior_citizen_count = 0, 0, 0, 0
    for age in ages:
        if age < 13:
            child_count += 1
        elif age >= 13 and age <= 19:
            teen_count += 1
        elif age >= 20 and age <= 59:
            adult_count += 1
        else:
            senior_citizen_count += 1

    print(f"child count is {child_count}")
    print(f"teen count is {teen_count}")
    print(f"adult count is {adult_count}")
    print(f"senior citizen count is {senior_citizen_count}")

age_group_identifier()

def shopping_offer_system():
    bill_amounts = [2000,15000,8000,1000,500,2500]
    for amount in bill_amounts:
        if amount > 5000:
            print("Free gifts + 20% off")
        elif amount > 3000:
            print('10% off')
        elif amount > 1000:
            print('5% off')
        else:
            print('No offer')

shopping_offer_system()

def number_pallindrome_checker():
    n = int(input("Enter a number: "))
    original = n
    reversed_num = 0
    if n < 0:
        print(f"{original} is NOT a Palindrome number.")
    else:
        while n > 0:
            digit = n % 10
            reversed_num = reversed_num * 10 + digit
            n //= 10
        if original == reversed_num:
            print(f"{original} is a Palindrome number.")
        else:
            print(f"{original} is NOT a Palindrome number.")

#number_pallindrome_checker()

def sum_of_even_odd_numbers():
    num = int(input("Enter a number: "))
    even_sum = 0
    odd_sum = 0
    while num > 0:
        digit = num % 10
        if digit % 2 == 0:
            even_sum += digit
        else:
            odd_sum += digit
        num //= 10

    print(f"Sum of even digits  : {even_sum}")
    print(f"Sum of odd digits : {odd_sum}")

#sum_of_even_odd_numbers()

def print_prime_numbers():
    for n in range(1, 101):
        count = 0
        for i in range(1, n + 1):
            if n % i == 0:
                count += 1
        if count == 2:
            print(n, end=" ")
print_prime_numbers()