from models.component import Component


class CPU(Component):
    def __init__(self, name, brand, price, socket, cores, threads, performance_score):
        super().__init__(name, brand, price) #run the parent constructor first
        self.socket = socket
        self.cores = cores
        self.threads = threads
        self.performance_score = performance_score

    #specs are overriden as CPU as extra attributes that need to be added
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