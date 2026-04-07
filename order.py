class Order:
  def __init__(self, order_id, customer_id):
    self.order_id = order_id
    self.customer_id = customer_id
    self.items = []
    self.total_amount = 0
    self.status = "pending"

  def add_item(self, item_name, quantity, price):
   total_amount = price * quantity
   self.items.append([item_name, quantity, price, total_amount])

  def calculate_total(self):
    total = 0
    for item in self.items:
      total += item[3]
    self.total_amount = total
    return total

  def set_status(self, status):
    self.status = status

  def display_info(self):
    print(f"Order ID: {self.order_id} - Customer ID: {self.customer_id}")
    print("Items:")
    for item in self.items:
      print(f"{item[0]} - Quantity: {item[1]} - Price: ${item[2]} - Total: ${item[3]}")
    print(f"Total Amount: ${self.total_amount}")
    print(f"Status: {self.status}")
    
    

    




