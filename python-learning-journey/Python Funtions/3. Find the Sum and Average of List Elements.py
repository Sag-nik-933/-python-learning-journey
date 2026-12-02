# Ask the user for numbers separated by spaces
user_input = input("Enter numbers separated by spaces: ")

# Convert the input text into a list of numbers
scores = [float(num) for num in user_input.split()]

# Calculate total sum and average
total_sum = sum(scores)
average = total_sum / len(scores)

print("Total Sum:", total_sum)
print("Average:", average)
