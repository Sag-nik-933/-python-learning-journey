s = "apple mango apple banana mango apple"
words = s.split()
freq = {}
for i in words:
    if i in freq:
        freq[i] += 1
    else:
        freq[i] = 1
print("Word frequency:", freq)