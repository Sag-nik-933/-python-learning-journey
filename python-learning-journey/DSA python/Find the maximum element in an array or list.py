numbers = [12, 45, 7, 89, 23]

# 1. Start by assuming the first element is the maximum
max_val = numbers[0]

# 2. Traverse (loop through) the list
for num in numbers:
    # 3. Compare the current element with our stored maximum
    if num > max_val:
        max_val = num  # Update the stored maximum

print(f"Maximum element = {max_val}")
