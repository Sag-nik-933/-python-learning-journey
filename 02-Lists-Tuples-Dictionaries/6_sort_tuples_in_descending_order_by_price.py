items = [('Pen', 10.5),
         ('Book', 50.0),
         ('Pencil', 5.5),
         ('Bag', 500.0)]
items.sort(key=lambda x: x[1], reverse=True)
print("Items sorted by price:")
print(items)