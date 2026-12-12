print("| Hello Sir |")
print("Menu: burger (50$) - pizza (120$)")

burger_price = 50
pizza_price = 120
burger_cost = 0
pizza_cost = 0

order1 = input("choose your first order (burger or pizza): ")
if order1 == "burger":
    q1 = int(input("how many burgers: "))
    burger_cost = burger_cost + (burger_price * q1)
    print("burger: " + str(burger_price * q1) + "$")
elif order1 == "pizza":
    q1 = int(input("how many pizzas: "))
    pizza_cost = pizza_cost + (pizza_price * q1)
    print("pizza: " + str(pizza_price * q1) + "$")
else:
    print("| this thing is not in my menu sir |")

order2 = input("choose your second order (burger or pizza): ")
if order2 == "burger":
    q2 = int(input("how many burgers: "))
    burger_cost = burger_cost + (burger_price * q2)
    print("burger: " + str(burger_price * q2) + "$")
elif order2 == "pizza":
    q2 = int(input("how many pizzas: "))
    pizza_cost = pizza_cost + (pizza_price * q2)
    print("pizza: " + str(pizza_price * q2) + "$")
else:
    print("| this thing is not in my menu sir |")

items_total = burger_cost + pizza_cost
pay_amount = items_total

if items_total > 0:
    print("Final price for both items: " + str(items_total) + "$")
    disc = input("do you want a discount? (yes or no): ")
    if disc == "yes":
        code = input("choose and write a code (SAVE10 for 10% or VIP20 for 20%): ")
        if code == "SAVE10":
            pay_amount = items_total - (items_total * 0.10)
            print("Discount applied (10%)")
        elif code == "VIP20":
            pay_amount = items_total - (items_total * 0.20)
            print("Discount applied (20%)")
        else:
            print("wrong code! No discount applied.")
    print("Amount you must pay: " + str(pay_amount) + "$")