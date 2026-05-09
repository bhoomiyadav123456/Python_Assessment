"""Q9. Develop a dictionary-based inventory management system where users can add products, update quantity,
search products, and display low-stock items."""
inventory = {}

while True:
    print("\n1.Add Product\n2.Update Quantity\n3.Search Product\n4.Low Stock\n5.Exit - Q9.Inventory_Management.py:6")
    choice = int(input("Enter choice: "))

    if choice == 1:
        name = input("Product Name: ")
        qty = int(input("Quantity: "))
        inventory[name] = qty

    elif choice == 2:
        name = input("Product Name: ")
        qty = int(input("New Quantity: "))
        inventory[name] = qty

    elif choice == 3:
        name = input("Product Name: ")
        print(inventory.get(name, "Not Found - Q9.Inventory_Management.py:21"))

    elif choice == 4:
        for k, v in inventory.items():
            if v < 5:
                print(k, v)

    elif choice == 5:
        break

    else:
        print("Invalid Choice - Q9.Inventory_Management.py:32")     

//Output:
//1.Add Product - Q9.Inventory_Management.py:35
//2.Update Quantity - Q9.Inventory_Management.py:36 
//3.Search Product - Q9.Inventory_Management.py:37
//4.Low Stock - Q9.Inventory_Management.py:38
//5.Exit - Q9.Inventory_Management.py:39    