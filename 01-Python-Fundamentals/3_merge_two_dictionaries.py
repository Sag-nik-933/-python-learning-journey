def merge(d1, d2):
    d3 = d1.copy()
    d3.update(d2)
    return d3
d1 = {'a': 10, 'b': 20, 'c': 30}
d2 = {'b': 50, 'd': 40}
d3 = merge(d1, d2)
print("Merged dictionary:", d3)