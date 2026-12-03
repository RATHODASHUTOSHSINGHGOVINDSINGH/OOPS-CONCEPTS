
class BaseLogger:
    def log(self, msg):
        print(f"[Base] {msg}")

class ConsoleLogger(BaseLogger):
    def log(self, msg):
        print(f"[Console] {msg}")

class FileLogger(BaseLogger):
    def log(self, msg):
        print(f"[File] {msg}")

class DualLogger( FileLogger,ConsoleLogger):
    pass

# Demonstration
 
logger = DualLogger()
logger.log("System alert")  # Triggers ConsoleLogger due to Left-to-Right MRO

print("\n--- Method Resolution Order ---")
print(DualLogger.mro())