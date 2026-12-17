total = 0
interest_rate = 0.03

for i in range(1, 13):
    amount = 50

    total += amount

    interest = total * (interest_rate / 12)

    total += interest

    print(f"Month {i}")
    print(f"Total saving: ${total:.2f}")
    print(f"Interest: ${interest:.2f}")

print(f"Final balance: ${total:.2f}")