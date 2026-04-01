from models.component import Component


class RAM(Component):
    def __init__(self, name, brand, price, capacity_gb, speed_mhz, ddr_type):
        super().__init__(name, brand, price)
        self.capacity_gb = capacity_gb
        self.speed_mhz = speed_mhz
        self.ddr_type = ddr_type

    def get_specs(self):
        specs = super().get_specs()
        specs.update({
            "capacity_gb": self.capacity_gb,
            "speed_mhz": self.speed_mhz,
            "ddr_type": self.ddr_type
        })
        return specs

    def __str__(self):
        return (
            f"{self.brand} {self.name} - ${self.price} | "
            f"{self.capacity_gb}GB {self.ddr_type} {self.speed_mhz}MHz"
        )