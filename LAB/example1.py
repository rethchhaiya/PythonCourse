total = 0.00

for i in range(1, 13):
    while True:
        amount = float(input(f"Enter your saving amount in months {i}: "))
        if amount <= 0:
            print("The amount must be positive")
            continue
        total += amount
        break
    print(f"Total saving: {total} in month: {i}")
    
print(f"Your total saving is: {total}$")
