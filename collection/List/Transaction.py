transaction = [-3, 2, 10, -4, 25, 50, -8]

deposit = [i for i in transaction if i > 0]
withdraw = [i for i in transaction if i < 0]

balance = sum(deposit) + sum(withdraw)

print(f"Deposite: {sum(deposit)}")
print(f"Withdraw: {sum(withdraw)}")
print(f"Balace: {balance}")

# total = 0
# for i in deposit:
    
#     total += i
# print(total)