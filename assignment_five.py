def count_numbers():
    no_of_positives, no_of_negatives, no_of_zeros = 0, 0, 0
    a = [12, -3, 0, -5, 10, 7]
    for num in a:
        if num > 0:
            no_of_positives += 1
        elif num < 0:
            no_of_negatives += 1
        else:
            no_of_zeros += 1
    print("Number of positives:", no_of_positives)
    print("Number of negatives:", no_of_negatives)
    print("Number of zeros:", no_of_zeros)

count_numbers()

def print_zero_index():
    a = [12, -3, 0, -5, 10, 7]
    for index in range(len(a)):
        if a[index] == 0:
            print("Index of zero:", index)

print_zero_index()

def check_number_greater_than_8():
    a = [12, -3, 0, -5, 10, 7]
    count = 0
    for num in a:
        if num > 8:
            count += 1
    print("Total numbers greater than 8:", count)

check_number_greater_than_8()

def check_number_occurrence():
    a = [12, 8, 10, 8, 10, 8, 5]
    num = int(input('Enter a number : '))
    count = 0
    for i in a:
        if i == num:
            count += 1
    print(f"Number {num} occurs {count} times in the list.")

#check_number_occurrence()

def print_numbers_in_reverse():
    a = [8, 12, 15, 5, 10]
    for i in range(len(a)-1, -1, -1):
        print(a[i], end=' ')


print_numbers_in_reverse()

def find_smallest_and_biggest_number():
    a = [8,12,15,5,10]
    smallest = a[0]
    biggest = a[0]
    for num in a:
        if num < smallest:
            smallest = num
        if num > biggest:
            biggest = num
    diff = biggest - smallest
    print(f"\nSmallest number is: {smallest}")
    print(f"Biggest number is: {biggest}")
    print(f"Difference between them is: {diff}")

find_smallest_and_biggest_number()

def find_largest_number_and_swap_index():
    a = [8, 12, 15, 5, 10]
    largest_index  = 0
    for index in range(len(a)):
        if a[index] > a[largest_index]:
            largest_index = index
    # Swap the largest number with the first element
    a[0], a[largest_index] = a[largest_index], a[0]
    print("List after swapping the largest number with the first element:", a)

find_largest_number_and_swap_index()