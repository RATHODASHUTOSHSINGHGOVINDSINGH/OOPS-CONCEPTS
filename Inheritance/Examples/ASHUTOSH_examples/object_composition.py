class CPU:
    def __init__(self, cores, clock_speed_ghz):
        self.cores = cores
        self.clock_speed_ghz = clock_speed_ghz

    def get_specs(self):
        return f"{self.cores} Cores @ {self.clock_speed_ghz} GHz"

class Memory:
    def __init__(self, size_gb):
        self.size_gb = size_gb

class Server:
    def __init__(self, cpu, memory):
        # Server HAS-A CPU and HAS-A Memory
        self.cpu = cpu
        self.memory = memory

    def display_config(self):
        print(f"Server Configuration:")
        print(f" - Processor: {self.cpu.get_specs()}")
        print(f" - RAM:       {self.memory.size_gb} GB")

# Demonstration
 
server_cpu = CPU(cores=16, clock_speed_ghz=3.5)
server_ram = Memory(size_gb=64)

my_server = Server(server_cpu, server_ram)
my_server.display_config()