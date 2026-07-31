items = {}

while True:

    print("\nInventory Management")
    print("1.Add Item")
    print("2.View Items")
    print("3.Update Quantity")
    print("4.Delete Item")
    print("5.Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        item = input("Item Name: ")
        qty = int(input("Quantity: "))
        items[item] = qty

    elif choice == "2":
        print(items)

    elif choice == "3":
        item = input("Item Name: ")
        qty = int(input("New Quantity: "))

        if item in items:
            items[item] = qty

    elif choice == "4":
        item = input("Item Name: ")

        if item in items:
            del items[item]

    elif choice == "5":
        break