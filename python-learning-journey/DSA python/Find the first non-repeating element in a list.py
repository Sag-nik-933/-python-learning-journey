def first_non_repeating(arr):
  freq = {}

  # Step 1: Count the frequency of each element
  for item in arr:
    freq[item] = freq.get(item, 0) + 1

  # Step 2: Traverse the original list to find the first element with count 1
  for item in arr:
    if freq[item] == 1:
      return item

  return None


# User input (numbers separated by spaces)
user_input = input("Enter list elements separated by spaces: ")
elements = [int(x) for x in user_input.split()]

result = first_non_repeating(elements)

if result is not None:
  print("First non-repeating element:", result)
else:
  print("No non-repeating element found.")
