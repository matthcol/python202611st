from dataclasses import dataclass
from abc import ABC, abstractmethod

@dataclass
class Form(ABC):
    name: str | None = None

    def __str__(self) -> str:
        return self.name if self.name is not None else ''

    @abstractmethod
    def translate(self, delta_x: float, delta_y: float) -> None:
        """translate this form in place with vector (delta_x, delta_y)"""