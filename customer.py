class Customer:
   def __init__(self, customer_id, name, phone):
    self.customer_id = customer_id
    self.name = name
    self.phone = phone
    self.orders = []

   def add_order(self, order_id):
    self.orders.append(order_id)

   def display_info(self):
    print(f"{self.customer_id} - {self.name} - {self.phone} - {self.orders}")

   def get_orders(self):
    return self.orders

   def to_file_string(self):
    order_strings = [order.to_file_string() for order in self.orders]
