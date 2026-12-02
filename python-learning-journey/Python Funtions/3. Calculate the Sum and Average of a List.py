def sum_and_average(numbers):
  if not numbers:
    return 0, 0
  total = sum(numbers)
  average = total / len(numbers)
  return total, average


# User input (numbers separated by spaces)
user_input = input("Enter numbers separated by spaces: ")
num_list = [float(x) for x in user_input.split()]

total_sum, avg = sum_and_average(num_list)
print(f"Sum: {total_sum}, Average: {avg}")
