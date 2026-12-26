numbers = [1, 2, 3, 4, 5, 6]

squares = map(lambda x : x**2, numbers)  # noqa: C417
# same as (x**2 for x in numbers)

print(list(squares))