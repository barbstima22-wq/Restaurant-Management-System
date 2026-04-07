from restaurant import Restaurant
from menu_item import MenuItem
from customer import Customer
from order import Order

def main():
  restaurant = Restaurant()

  while True:
    print("\nRestaurant Management System")
    print("1. Add menu Item")
    print("2. Add Customer")
    print("3. Show menu")
    print("4. Show customers")
    print("5. Create Order")
    print("6. Show orders")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
      item_id = input("Enter item ID: ")
      name = input("Enter item name: ")
      price = float(input("Enter item price: "))
      category = input("Enter item category: ")
      
      item = MenuItem(item_id, name, price, category)
      restaurant.add_menu_item(item)
      print("Menu item added successfully!")

    elif choice == "2":
      customer_id = input("Enter customer ID: ")
      name = input("Enter customer name: ")
      phone = input("Enter customer phone number: ")

      customer = Customer(customer_id, name, phone)
      restaurant.add_customer(customer)
      print("Customer added successfully!")

    elif choice == "3":
      print("Menu:")
      for item in restaurant.menu_items:
        item.display_info()

    elif choice == "4":
      print("Customers:")
      for customer in restaurant.customers:
        customer.display_info()

    elif choice == "5":
      customer_id = input("Enter customer ID: ")
      order = restaurant.create_order(customer_id)

      if order is not None:
        print("Order created successfully!")

    elif choice == "6":
      print("Orders:")
      for order in restaurant.orders:
        order.display_info()

    elif choice == "7":
      print("Exiting the program.")
      break

    else:
         print("Invalid choice. Please try again.")

main()

   

