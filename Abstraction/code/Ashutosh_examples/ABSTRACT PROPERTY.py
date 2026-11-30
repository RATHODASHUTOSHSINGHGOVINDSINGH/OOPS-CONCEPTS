from abc import ABC, abstractmethod


class ReadingMaterial(ABC):
    @property
    @abstractmethod
    def length_info(self) -> str:
        pass


class Novel(ReadingMaterial):
    def __init__(self, pages: int):
        self._pages = pages

    @property
    def length_info(self) -> str:
        return f"{self._pages} pages"


novel = Novel(320)
print(novel.length_info)  # Accessed like an attribute, no parentheses ()