menu = {"pizza":99.00,
        "Nachos":55.00,
        "Popcorn":60.00,
        "Chips": 25.00,
        "Soda": 15.00,
        "Water": 10.00}

cart = []
total = 0

print("------MENU------")

for key, value in menu.items():
    print(f"{key:10}: {value:.2f}")
print("----------------")

while True:
    food = input("What would you like (q to quit)? ").lower()
    if food=="q":
        break
    elif menu.get(food) is not None:
        cart.append(food)


print("-------YOUR ORDER-------")
for food in cart:
    total = total + menu.get(food)
    print(food, end=" ")

print()
print(f"Total price: {total:.2f}")
