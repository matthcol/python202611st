# module point

from dataclasses import dataclass
import math
from typing import override

from geometry.form import Form


type float_int = int | float
type coords = tuple[float_int, float_int]

@dataclass
class Point(Form):
    """class representing a 2D point with its coordinates (x, y) ans its name

    Example:
        p1 = Point(12.5, 5.4, 'A')
        p2 = Point(x=12.5, y=7.2, name='B')
    """

    x: float = 0.0
    y: float = 0.0

    # implments builtin str()
    def __str__(self) -> str:
        displayed_name = super().__str__()
        return f"{displayed_name}({self.x:0.3f}, {self.y:0.3f})"

    # implements operator '+='
    # def __iadd__(self, other: float_int | coords) -> Point:
    #     if type(other) is float or type(other) is int:
    #         self.x += float(other)
    #         self.y += float(other)
    #     elif type(other) is tuple:
    #         self.x += float(other[0])
    #         self.y += float(other[1])
    #     else:
    #         return NotImplemented
    #     return self
    def __iadd__(self, other: float_int | coords) -> Point:
        match other:
            case int() | float():
                self.x += float(other)
                self.y += float(other)
            case (x_other, y_other):
                self.x += float(x_other)
                self.y += float(y_other)
            case _:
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

    @override
    def translate(self, delta_x: float, delta_y: float) -> None:
        self += (delta_x, delta_y)


@dataclass
class WeightedPoint(Point):
    weight: float = 1.0

    @override
    def __str__(self) -> str:
        return f"{super().__str__()}#{self.weight:0.3f}"