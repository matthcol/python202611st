# module point

from dataclasses import dataclass
import math

type float_int = int | float
type coords = tuple[float_int, float_int]

@dataclass
class Point:
    """class representing a 2D point with its coordinates (x, y) ans its name

    Example:
        p1 = Point(12.5, 5.4, 'A')
        p2 = Point(x=12.5, y=7.2, name='B')
    """

    x: float = 0.0
    y: float = 0.0
    name: str | None = None

    # implments builtin str()
    def __str__(self) -> str:
        displayed_name = self.name if self.name is not None else ''
        return f"{displayed_name}({self.x:0.3f}, {self.y:0.3f})"

    # implements operator '+='
    def __iadd__(self, other: float_int | coords) -> Point:
        if type(other) is float or type(other) is int:
            self.x += float(other)
            self.y += float(other)
        elif type(other) is tuple:
            self.x += float(other[0])
            self.y += float(other[1])
        else:
            return NotImplemented
        return self

    # def distance(self, other: 'Point') -> float:  # python <3.14
    def distance(self, other: Point) -> float: # python >= 3.14
        # return math.sqrt(
        #     (self.x - other.x)**2
        #     + (self.y - other.y)**2
        # )
        return math.hypot(
            self.x - other.x,
            self.y - other.y,
        )
