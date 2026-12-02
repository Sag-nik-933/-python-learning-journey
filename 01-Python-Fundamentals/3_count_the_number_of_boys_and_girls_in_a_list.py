L = [('Rahul', 'Boy'), ('Priya', 'Girl'),
     ('Aman', 'Boy'), ('Riya', 'Girl'),
     ('Rohit', 'Boy')]
boys = 0
girls = 0
for i in L:
    if i[1] == 'Boy':
        boys += 1
    else:
        girls += 1
print("Number of boys:", boys)
print("Number of girls:", girls)