#composition class as this class contains objects needed to make pc
class PCBuild:
    def __init__(self, cpu=None, gpu=None, ram=None, storage=None, motherboard=None, psu=None):
        self.cpu = cpu
        self.gpu = gpu
        self.ram = ram
        self.storage = storage
        self.motherboard = motherboard
        self.psu = psu

    def total_cost(self):
        components = [self.cpu, self.gpu, self.ram, self.storage, self.motherboard, self.psu]
        return sum(component.price for component in components if component is not None)

    def total_performance(self):
        score = 0
        if self.cpu:
            score += self.cpu.performance_score
        if self.gpu:
            score += self.gpu.performance_score
        return score

    def is_complete(self):
        return all([
            self.cpu,
            self.gpu,
            self.ram,
            self.storage,
            self.motherboard,
            self.psu
        ])

    def build_summary(self):
        return (
            f"CPU: {self.cpu}\n"
            f"GPU: {self.gpu}\n"
            f"RAM: {self.ram}\n"
            f"Storage: {self.storage}\n"
            f"Motherboard: {self.motherboard}\n"
            f"PSU: {self.psu}\n"
            f"Total Cost: ${self.total_cost()}\n"
            f"Performance Score: {self.total_performance()}"
        )