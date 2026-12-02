# Take space-separated numbers as input and convert them to a list of integers
numbers = list(map(int, input("Enter numbers separated by space: ").split()))
# Find the largest and smallest elements
largest = max(numbers)
smallest = min(numbers)

print("Largest element:", largest)
print("Smallest element:", smallest)
