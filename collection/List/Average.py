score = [
    [99, 60, 75],
    [50, 45, 90],
    [55, 77, 66]
]

total = []
average = [sum(i) / len(score) for i in score]

print([f"Average: {a:.2f}" for a in average])

# print(len(score))

# for i in score:
#     total.append(sum(i))
#     average.append(sum(i) / len(i))

# print(total)
# print([f"Average: {a:.2f}" for a in average])