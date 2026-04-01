from models.component import Component


class GPU(Component):
    def __init__(self, name, brand, price, vram, performance_score):
        super().__init__(name, brand, price)
        self.vram = vram
        self.performance_score = performance_score

    def get_specs(self):
        specs = super().get_specs()
        specs.update({
            "vram": self.vram,
            "performance_score": self.performance_score
        })
        return specs

    def __str__(self):
        return f"{self.brand} {self.name} - ${self.price} | VRAM: {self.vram}GB"