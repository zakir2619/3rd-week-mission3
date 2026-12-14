
import shop_utils

orders = [
    {"id": 101, "customer": "Rafi", "district": "Dhaka",
     "items": [{"name": "T-shirt", "price": 350, "qty": 2},
               {"name": "Cap", "price": 200, "qty": 1}]},

    {"id": 102, "customer": "Nila", "district": "Chattogram",
     "items": [{"name": "Panjabi", "price": 1200, "qty": 1}]},

    {"id": 103, "customer": "Rafi", "district": "Dhaka",
     "items": [{"name": "T-shirt", "price": 350, "qty": 1},
               {"name": "Panjabi", "price": 1200, "qty": 1}]},

    {"id": 104, "customer": "Tania", "district": "Sylhet",
     "items": [{"name": "Cap", "price": 200, "qty": 3}]},

    {"id": 105, "customer": "Nila", "district": "Chattogram",
     "items": [{"name": "T-shirt", "price": 350, "qty": 4}]},
]

total_sales = 0
total_delivery = 0

product_sales = {}
district_sales = {}
customer_sales = {}

unique_districts = set()

largest_order = 0
largest_order_id = None


# order part

for order in orders:

    order_id = order["id"]
    customer = order["customer"]
    district = order["district"]

    product_total = shop_utils.order_total(order)
    delivery = shop_utils.delivery_charge(district)
    grand_total = product_total + delivery

    print(f"\nOrder #{order_id}")
    print("Product Price:", product_total)
    print("Delivery Charge:", delivery)
    print("Grand Total:", grand_total)

    total_sales += product_total
    total_delivery += delivery

    if district in district_sales:
        district_sales[district] += product_total
    else:
        district_sales[district] = product_total

    if customer in customer_sales:
        customer_sales[customer] += product_total
    else:
        customer_sales[customer] = product_total

    
    unique_districts.add(district)

    if product_total > largest_order:
        largest_order = product_total
        largest_order_id = order_id

    for item in order["items"]:

        name = item["name"]
        price = item["price"]
        qty = item["qty"]

        revenue = price * qty

        if name in product_sales:
            product_sales[name]["qty"] += qty
            product_sales[name]["revenue"] += revenue
        else:
            product_sales[name] = {
                "qty": qty,
                "revenue": revenue
            }


print("\n========== SALES REPORT ==========")

print("Total Sales:", total_sales)
print("Total Delivery:", total_delivery)
print("Total Collection:", total_sales + total_delivery)


print("\n========== PRODUCT SALES ==========")

for name, data in product_sales.items():
    print(
        name,
        "| Quantity:", data["qty"],
        "| Revenue:", data["revenue"]
    )


print("\n========== DISTRICT SALES ==========")

for district, amount in district_sales.items():
    print(district, ":", amount)

best_district = max(district_sales, key=district_sales.get)

print("Best District:", best_district)

best_customer = max(customer_sales, key=customer_sales.get)

print(
    f"Best Customer: {best_customer} ({customer_sales[best_customer]})"
)


print(
    f"Largest Order: #{largest_order_id} ({largest_order})"
)

print("Unique Districts:", unique_districts)
print("Total Districts:", len(unique_districts))
