from models.component import Component


class CPU(Component):
    def __init__(self, name, brand, price, socket, cores, threads, performance_score):
        super().__init__(name, brand, price)
        self.socket = socket
        self.cores = cores
        self.threads = threads
        self.performance_score = performance_score

    def get_specs(self):
        specs = super().get_specs()
        specs.update({
            "socket": self.socket,
            "cores": self.cores,
            "threads": self.threads,
            "performance_score": self.performance_score
        })
        return specs

    def __str__(self):
        return (
            f"{self.brand} {self.name} - ${self.price} | "
            f"{self.cores} cores / {self.threads} threads | "
            f"Socket: {self.socket}"
        )