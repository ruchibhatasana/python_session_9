from functools import reduce

def order_total(prices):
    total = reduce(lambda a, b: a + b, prices)

    final_total = (lambda amount: amount - 15 if amount > 200 else amount)(total)

    return final_total

order1 = [60, 50, 70]       # Total = 180
order2 = [100, 50, 50]      # Total = 200
order3 = [100, 80, 80]      # Total = 260

print("Order 1 Total:", order_total(order1))
print("Order 2 Total:", order_total(order2))
print("Order 3 Total:", order_total(order3))


# Output:
# Order 1 Total: 180
# Order 2 Total: 200
# Order 3 Total: 245
