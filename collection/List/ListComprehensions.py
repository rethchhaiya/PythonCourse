numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9 ,10]

even = []
odd = []

for i in numbers:
    if i % 2 == 0:
        even.append(i)
    else:
        odd.append(i)

print(f"This is even numbers: {even}")
print(f"This is odd numbers: {odd}")

com_even = [i for i in numbers if i % 2 == 0 ]
com_odd = [i for i in numbers if i % 2 != 0]

print(com_even)
print(com_odd)

# print(numbers)
# print(comprehension)
