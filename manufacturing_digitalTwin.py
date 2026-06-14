import random
class ConveyorBelt:
    def __init__(self,length=10) -> None:
        self.length = length
        self.product_on_belt = []

    def add_product(self,product):
            if len(self.product_on_belt)<self.length:
                 self.product_on_belt.append(product)
                 print(f"Product {product} is added on belt")
            else:
                 print("Belt is full")  

    def move_belt(self):
            if self.product_on_belt:
              moved_product = self.product_on_belt.pop(0)
              print(f"Product {moved_product} is along the belt")

            else: 
                 print("Belt is empty")   


class ManufacturingDigitalTwin:
    def __init__(self,conveyor_belt):
          self.conveyor_belt = conveyor_belt 

    def simulate_production(self,num_steps=5):
         for i in range(num_steps):
            random_product =  f"product-{random.randint(1,100)}"
            self.conveyor_belt.add_product(random_product)
            self.conveyor_belt.move_belt()   


conveyor_belt =   ConveyorBelt(length=5)        

manufacturing_twin = ManufacturingDigitalTwin(conveyor_belt = conveyor_belt)

manufacturing_twin.simulate_production()