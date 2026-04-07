from menu_item import MenuItem
from order import Order
from customer import Customer

class Restaurant:
  def __init__(self):
    self.menu_items = []
    self.orders = []
    self.customers = []
    
  def add_menu_item(self, item):
    self.menu_items.append(item)

  def add_customer(self,customer):
    self.customers.append(customer)
    
  def find_menu_item(self, item_id):
    for item in self.menu_items:
      if item.item_id == item_id:
        return item
    return None

  def find_customer(self, customer_id):
    for customer in self.customers:
      if customer.customer_id == customer_id:
        return customer
    return None
    
  def create_order(self, customer_id):
    customer = self.find_customer(customer_id)
    
    if customer is None:
        print (f"Customer with ID {customer_id} not found.")
        return None

    order_id = "0" + str(len(self.orders) + 1)
    order = Order(order_id, customer_id)
    customer.add_order(order)

    while True:
      item_id = input("Enter item ID (or 'done' to finish): ")

      if item_id.lower() == "done":
        break

      item = self.find_menu_item(item_id)

      if item is None:
        print(f"Item with ID {item_id} not found in the menu.")
        continue

      quantity = int(input("Enter quantity: "))
      price = item.get_price()
      order.add_item(item.name, quantity, price)

    order.calculate_total()
    self.orders.append(order)
    return order

       
  

    

  
  
  
