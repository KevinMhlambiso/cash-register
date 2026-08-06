menu = {"pizza": 40.00,
        "nachos": 80.00,
        "popcorn": 60.00,
        "fries": 50.00,
        "chips": 20.00,
        "drinks": 20.00
}

cart = []
total = 0

print("---------- MENU ------------")
for key, value in menu.items():
    print(f"{key:10}: R{value}")
print("-----------------------------")

while True:
    food = input("select an item (Q to quit)")
    if food == "q":
        break
    elif menu.get(food) is not None:
        cart.append(food)

print("---------- YOUR ORDER ------------")
for food in cart:
    total += menu.get(food)
    print(food, end=" ")

print()
print(f"total is: R{total:.2f}")

print(cart)

print("-----------------------------")