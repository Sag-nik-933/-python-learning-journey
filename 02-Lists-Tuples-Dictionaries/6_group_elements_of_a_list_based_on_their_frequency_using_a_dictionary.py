L = ['a', 'b', 'a', 'c', 'b', 'a', 'd', 'c']
freq = {}
for i in L:
    if i in freq:
        freq[i] += 1
    else:
        freq[i] = 1
print("Frequency of elements:", freq)