from models.component import Component


class Motherboard(Component):
    def __init__(self, name, brand, price, socket, supported_ddr):
        super().__init__(name, brand, price)
        self.socket = socket
        self.supported_ddr = supported_ddr

    def get_specs(self):
        specs = super().get_specs()
        specs.update({
            "socket": self.socket,
            "supported_ddr": self.supported_ddr
        })
        return specs

    def __str__(self):
        return (
            f"{self.brand} {self.name} - ${self.price} | "
            f"Socket: {self.socket} | Supports: {self.supported_ddr}"
        )