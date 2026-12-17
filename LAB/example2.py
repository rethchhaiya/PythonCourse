fixed_saving = 50.0
interest_rate = 0.03
total = 0.0
interest_amount = 0.0

for i in range(1, 13): 
    interest = total * (interest_rate / 12)
    total += fixed_saving
    # print(total)
    
    interest_amount += interest

    # print(f"{i}.Total interest: {interest_amount}")
print(f"Total interest: {interest_amount}$")
print(f"Total amount with no interest: {total}$")
print(f"Total amount with interest: {total + interest_amount}$")