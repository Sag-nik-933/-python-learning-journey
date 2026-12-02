t = tuple(i * 10 for i in range(1, 11))
print("Tuple:", t)
a, b, c, d, e, f, g, h, i, j = t
print("10 variables:", a, b, c, d, e, f, g, h, i, j)
x, *_, y = t
print("First value:", x)
print("Last value:", y)
i, *temp, j = t
print("First value:", i)
print("Middle values:", temp)
print("Last value:", j)