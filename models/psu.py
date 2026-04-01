from models.component import Component


class PSU(Component):
    def __init__(self, name, brand, price, wattage, efficiency_rating):
        super().__init__(name, brand, price)
        self.wattage = wattage
        self.efficiency_rating = efficiency_rating

    def get_specs(self):
        specs = super().get_specs()
        specs.update({
            "wattage": self.wattage,
            "efficiency_rating": self.efficiency_rating
        })
        return specs

    def __str__(self):
        return (
            f"{self.brand} {self.name} - ${self.price} | "
            f"{self.wattage}W {self.efficiency_rating}"
        )