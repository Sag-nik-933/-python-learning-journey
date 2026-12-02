def count_frequencies(arr):
    freq = {}
    for num in arr:
        freq[num] = freq.get(num, 0) + 1
    return freq

# 1. Take array size (optional, common in DSA platforms like HackerRank/Codeforces)
n = int(input("Enter the number of elements: "))

# 2. Take space-separated integers as input
arr = list(map(int, input("Enter the elements separated by space: ").split()))

# Optional safeguard to ensure only 'n' elements are processed
arr = arr[:n]

# 3. Count and print frequencies
result = count_frequencies(arr)

print("\nElement Frequencies:")
for element, count in result.items():
    print(f"{element} -> {count}")
