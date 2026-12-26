products = [
    ("Keyboard", 75, 4.5),
    ("Mouse", 30, 4.8),
    ("Monitor", 220, 4.8),
    ("USB Hub", 20, 4.2),
]

# print(products[0][2])

# sorted syntax 
# sorted(iterable, key=none, reverse=False)

expected =  sorted(products, key=lambda items: (-items[2], items[1]))

print(expected)
