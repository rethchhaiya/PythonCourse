money = [5, 2, 25, 75, 50, 1]

exchange_rate = 4100

amount = [i * exchange_rate for i in money if i * exchange_rate >= 200000]
not_amount = [i * exchange_rate if i * exchange_rate > 200000 else 0 for i in money]

print(f"Amount: {amount}")

print(f"Not amount: {not_amount}")
# total = 1
# for i in money:
#     total = i * exchange_rate
#     if total >= 200000:
#         amount.append(total)
# print(f"Amount: {amount}")
