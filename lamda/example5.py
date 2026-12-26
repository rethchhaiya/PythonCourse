
# this function return function
def make_discount(percent):
    return lambda price: price * (1 - percent / 100)

# this varible is a function that has a paramter called price
vip_discount = make_discount(20)

# print(vip_discount)
print(vip_discount(150))