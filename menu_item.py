class MenuItem:
  def __init__(self, item_id, name, price, category):
    self.item_id = item_id
    self.name = name
    self.price = price
    self.category = category

  def display_info(self):
    print(f"Item ID: {self.item_id} - {self.name} - {self.price} - {self.category}")
    
  def update_price(self, new_price):
    self.price = new_price
    
  def get_price(self):
    return self.price
  
  def to_file_string(self):
    return f"{self.item_id}, {self.name}, {self.price}, {self.category}\n"
          


    
