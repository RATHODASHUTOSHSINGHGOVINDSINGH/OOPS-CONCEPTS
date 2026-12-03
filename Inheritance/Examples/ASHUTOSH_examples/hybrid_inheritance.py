
class Machine:
    def boot(self):
        print("Machine starting up...")

class NetworkDevice(Machine):
    def connect(self):
        print("Connecting to network...")

class StorageDevice(Machine):
    def mount(self):
        print("Mounting storage drive...")

class NetworkAttachedStorage(NetworkDevice, StorageDevice):
    def sync_data(self):
        print("Syncing network storage data...")

# Demonstration
 
nas = NetworkAttachedStorage()
nas.boot()       # Derived from Machine through MRO
nas.connect()    # Derived from NetworkDevice
nas.mount()      # Derived from StorageDevice
nas.sync_data()  # Subclass specific method