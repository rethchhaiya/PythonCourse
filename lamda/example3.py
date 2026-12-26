shipments = [
    {"id": "S01", "status": "delivered"},
    {"id": "S02", "status": "in_transit"},
    {"id": "S03", "status": "delivered"},
]

# filter syntax
# filter(function, iterable)

expected = filter(lambda s : s["status"] == "delivered" , shipments)

print(list(expected))