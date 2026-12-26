prices = [12.0, 25.5, 8.0, 40.0]


# map syntax
# map(function, iterable)

# we use list to cover the map so we don't have to use list when we want to show the items
expected = list(map(lambda x : round(x * 1.10, 2), prices))  # noqa: C417

print(expected)