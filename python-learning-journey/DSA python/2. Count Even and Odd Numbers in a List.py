# Ask the user for numbers separated by spaces
user_input = input("Enter whole numbers separated by spaces: ")

# Convert the input text into a list of integers
numbers = [int(num) for num in user_input.split()]

even_count = 0
odd_count = 0

# Check each number in the list
for num in numbers:
    if num % 2 == 0:
        even_count += 1
    else:
        odd_count += 1

print("Even numbers count:", even_count)
print("Odd numbers count:", odd_count)
