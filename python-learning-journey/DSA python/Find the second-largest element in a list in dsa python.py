# 1. Take numbers from the user
nums = list(map(int, input("Enter numbers separated by space: ").split()))

# 2. Remove duplicates using set() and sort the list
unique_nums = sorted(set(nums))

# 3. Check if there are at least 2 unique numbers
if len(unique_nums) < 2:
    print("No second largest number.")
else:
    # The second last item in a sorted list is the second largest
    print("Second largest:", unique_nums[-2])
