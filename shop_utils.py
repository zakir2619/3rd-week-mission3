
def order_total(order):
    total = 0

    for item in order["items"]:
        total += item["price"] * item["qty"]

    return total


def delivery_charge(district):
    if district == "Dhaka":
        return 60
    else:
        return 120
