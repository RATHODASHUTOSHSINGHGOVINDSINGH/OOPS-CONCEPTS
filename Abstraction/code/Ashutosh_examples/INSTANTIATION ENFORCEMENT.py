from abc import ABC, abstractmethod


class Appliance(ABC):
    @abstractmethod
    def turn_on(self) -> str:
        pass

    @abstractmethod
    def turn_off(self) -> str:
        pass


# Forgot turn_off()!
class IncompleteMicrowave(Appliance):
    def turn_on(self) -> str:
        return "Microwave started"
    def turn_off(self) -> str:
        return "MIcrowave OFF"
    
mw = IncompleteMicrowave()
print(mw.turn_on())
print(mw.turn_off())


# try:
#     mw = IncompleteMicrowave()
# except TypeError as error:
#     print("Cannot create object:", error)