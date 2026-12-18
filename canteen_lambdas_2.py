
menu = [
    ("Dosa", 60, True),
    ("Pizza", 120, True),
    ("Burger", 80, True),
    ("Sandwich", 50, True),
    ("Samosa", 20, True),
    ("Pasta", 100, True),
    ("Egg Roll", 70, False),
    ("Noodles", 90, True)
]

gst_menu = lambda item: (
    item[0].upper(),
    round(item[1] * 1.05, 2)
)

result = list(map(gst_menu, menu))

print("CANTEEN MENU WITH 5% GST")
for item in result:
    print(item)

check_veg = lambda item: item[2] == True and item[1] <= 60

filtered_menu = list(filter(check_veg, menu))

print("\nVEGETARIAN ITEMS UNDER ₹60")
for item in filtered_menu:
    print(item)
