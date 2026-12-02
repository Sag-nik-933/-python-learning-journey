# Take space-separated elements as input
items = input("Enter elements separated by space: ").split()

# Empty dictionary to store frequencies
freq = {}

# Count each element
for item in items:
    freq[item] = freq.get(item, 0) + 1

# Print the results
for key, value in freq.items():
    print(f"{key}: {value}")
