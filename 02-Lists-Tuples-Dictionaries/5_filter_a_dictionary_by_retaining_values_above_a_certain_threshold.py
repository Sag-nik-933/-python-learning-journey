d = {'A': 45, 'B': 80, 'C': 65, 'D': 30, 'E': 90}
threshold = 50
new_d = {}
for k, v in d.items():
    if v > threshold:
        new_d[k] = v
print("Filtered dictionary:", new_d)