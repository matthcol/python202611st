from abc import ABC, abstractmethod

# interface UML => classe abstraite avec uniquement des méthodes abstraites

class Mesurable2D(ABC):

    @abstractmethod
    def area(self) -> float:
        """compute area"""

    @abstractmethod
    def perimeter(self) -> float:
        """compute perimeter"""