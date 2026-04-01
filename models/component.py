class Component:
    def __init__(self, name, brand, price):
        self.name = name
        self.brand = brand
        self.price = price

    #returns dictionary of attributes
    def get_specs(self):
        return {
            "name": self.name,
            "brand": self.brand,
            "price": self.price
        }

    #how printing an objkect would look like
    def __str__(self):
        return f"{self.brand} {self.name} - ${self.price}"