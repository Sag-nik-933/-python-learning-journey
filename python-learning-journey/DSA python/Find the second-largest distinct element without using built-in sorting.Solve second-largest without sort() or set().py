# 1. Get user input as space-separated numbers
user_input = input("Enter numbers separated by spaces: ")

# Convert the input string into a list of integers
numbers = [int(x) for x in user_input.split()]

# 2. Initialize variables to negative infinity
largest = float('-inf')
second_largest = float('-inf')

# 3. Loop through each number once
for num in numbers:
    if num > largest:
        second_largest = largest  # Old largest becomes second largest
        largest = num             # Update new largest
    elif num > second_largest and num != largest:
        second_largest = num      # Update second largest if distinct

# 4. Print the result
if second_largest == float('-inf'):
    print("There is no second-largest distinct element.")
else:
    print("Second-largest distinct element:", second_largest)
