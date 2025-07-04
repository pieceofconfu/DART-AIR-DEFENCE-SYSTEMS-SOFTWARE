from abc import ABC, abstractmethod

class IFire(ABC):
    @abstractmethod
    def fire(self):
        print("abstract fire calisti")
        pass