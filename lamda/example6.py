from functools import reduce

numbers = [1, 2, 3, 4] 

# syntax: reduce(function, iterable[initializer])

# funtion: take two argument and return single value 
# iterable: the sequence to be reduced
# initializer: (optional)

# error 
# product = reduce(lambda x: x * x, numbers) 


# x represent as the value from previous step (old value after calculate)
# y represent as the next value from the list (next value from the list)
product = reduce(lambda x, y: x * y, numbers) 


# find largest number using reduce
# product = reduce(lambda result, current: result if result > current else current, numbers)

print(product)