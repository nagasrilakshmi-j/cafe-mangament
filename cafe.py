menu = {
    "pizza": 40,
    "pasta": 50,
    "Burger": 60,
    "Salad": 70,
    "coffe": 10,
    "tea": 20,
    "egg puff": 30,
    "chicken puff": 80,
}

print("welcome to sri ganesh cafe")
print(
    "pizza Rs40\npasta RS50\nBurger RS60\nSalad RS70\n"
    "coffe RS10\ntea RS20\negg puff RS30\nchicken puff Rs80"
)

order_total = 0
item_1 = input("enter the name of item you wat to order = ")
if item_1 in menu:
    order_total += menu[item_1]
    print(f"your item {item_1} has been added to ur order")
else:
    print(f"order item {item_1} is not avaiable order something else we can serve you sorry for this time")

another_order = input("do u wnat to order another item? (yes/no)")
if another_order == "yes":
    item_2 = input("enter the name of the second item please =")
    if item_2 in menu:
        order_total += menu[item_2]
        print(f"item {item_2} has been added to order")
    else:
        print(f"ordered item {item_2} is not avaialable")

print(f"The total amount of items is {order_total}")
print(f"thanks for ordering and visting our cafe")