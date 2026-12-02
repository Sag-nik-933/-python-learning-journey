shares = [
    ('TCS', '10-01-2025', 1000, 10, 1200),
    ('Infosys', '15-02-2025', 1500, 5, 1400),
    ('Wipro', '20-03-2025', 500, 20, 600)
]
total_cost = 0
total_selling = 0
for s in shares:
    cost = s[2] * s[3]
    selling = s[4] * s[3]
    total_cost += cost
    total_selling += selling
gain_loss = total_selling - total_cost
percentage = (gain_loss / total_cost) * 100
print("Total cost of portfolio:", total_cost)
print("Total amount gained/lost:", gain_loss)
print("Percentage profit/loss:", percentage, "%")