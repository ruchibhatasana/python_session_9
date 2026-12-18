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