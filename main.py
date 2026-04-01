from models.cpu import CPU
from models.gpu import GPU
from models.ram import RAM
from models.storage import Storage
from models.motherboard import Motherboard
from models.psu import PSU
from models.pc_build import PCBuild

cpu = CPU("i5-13400F", "Intel", 320, "LGA1700", 10, 16, 82)
gpu = GPU("RTX 4060", "NVIDIA", 500, 8, 85)
ram = RAM("Vengeance", "Corsair", 90, 16, 3200, "DDR4")
storage = Storage("NV2", "Kingston", 100, 1000, "SSD")
motherboard = Motherboard("B760M DS3H", "Gigabyte", 180, "LGA1700", "DDR4")
psu = PSU("CX650", "Corsair", 120, 650, "Bronze")

build = PCBuild(cpu, gpu, ram, storage, motherboard, psu)

print(build.build_summary())