from abc import ABC, abstractmethod

class IRestrictedArea(ABC):
    @abstractmethod
    def restricted_area(self):
        pass