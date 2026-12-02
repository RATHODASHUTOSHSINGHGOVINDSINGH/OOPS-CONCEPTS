from abc import ABC, abstractmethod


class Dish(ABC):
    def __init__(self, name: str):
        self.name = name

    @abstractmethod
    def cook(self) -> str:
        pass


class Tea(Dish):
    def cook(self) -> str:
        return f"Boiling water, tea leaves, and milk for {self.name}"


class Toast(Dish):
    def cook(self) -> str:
        return f"Toasting bread slices until golden for {self.name}"


print(Tea("Masala Chai").cook())
print(Toast("Butter Toast").cook())