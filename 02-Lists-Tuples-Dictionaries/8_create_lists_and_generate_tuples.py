names = ['Rajbir', 'Nandini', 'Sonamoni', 'Sourav']
roll = [101, 102, 103, 104]
marks = [85, 90, 78, 95]
L = list(zip(names, roll, marks))
print("List of tuples:")
print(L)
T1 = tuple(names)
T2 = tuple(roll)
T3 = tuple(marks)
print("Tuple of names:", T1)
print("Tuple of roll numbers:", T2)
print("Tuple of marks:", T3)