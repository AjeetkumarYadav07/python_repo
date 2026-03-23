# 1. Define menu dictionary
# 2. Initialize empty order dictionary

# 3. Loop:
#     a. Show menu
#     b. Ask user to pick item
#     c. Ask quantity
#     d. Add to order dictionary
#     e. Ask if they want to add more
#        - If yes, repeat loop
#        - If no, break

# 4. Calculate total bill
# 5. Print order summary and total


# menuItem = {
#     "Noodles" : 34,
#     "Maggie"  : 50,
#     "Samosa"  : 20,
#     "Pizza"   : 100,
#     "Pasata"  : 80,
# }



# print("Welcome in AK Resturdant  our menu is:")
# print(" 1.Noodle: Rs34\n 2.Maggie: Rs50\n 3.Samosa: Rs20\n 4.Pizza: Rs100\n")

# order_total = 0 

# item_1 = input("Enter the food item you want to order = ")
# if item_1 in menuItem:
#     order_total += menuItem[item_1]
#     print(f"your item {item_1} is added in your order ")

# elif:
#     print("Please order only listed item ")
    


# another_order = input("do you want another item? (Yes/No) ")
# elif(another_order == "Yes"):
#     item_2 = input("Enter the your 2 food item = ")
#     order_total += menuItem[item_2]
#     print(f"Your 2nd item {order_total} is added ")

# else:
#     print(f"thank you for order your bill is {order_total} ")    

    




menuItem = {
    "noodles": 34,
    "maggie": 50,
    "samosa": 20,
    "pizza": 100,
    "pasta": 80,
}

print("Welcome to AK Restaurant 🍽️")
print("Menu:")
for item, price in menuItem.items():
    print(f"{item.title()} : Rs{price}")

order_total = 0

while True:
    item = input("\nEnter the food item you want: ").lower()

    if item in menuItem:
        order_total += menuItem[item]
        print(f"{item.title()} added to your order ✅")
    else:
        print("❌ Item not available. Please choose from menu.")
        continue  # skip rest and ask again

    another = input("Do you want to add another item? (yes/no): ").lower()

    if another != "yes":
        break

print(f"\n🧾 Your total bill is: Rs{order_total}")
print("Thank you for ordering! 😊")