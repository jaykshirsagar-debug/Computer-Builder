from models.component import Component


class Storage(Component):
    def __init__(self, name, brand, price, capacity_gb, storage_type):
        super().__init__(name, brand, price)
        self.capacity_gb = capacity_gb
        self.storage_type = storage_type

    def get_specs(self):
        specs = super().get_specs()
        specs.update({
            "capacity_gb": self.capacity_gb,
            "storage_type": self.storage_type
        })
        return specs

    def __str__(self):
        return (
            f"{self.brand} {self.name} - ${self.price} | "
            f"{self.capacity_gb}GB {self.storage_type}"
        )