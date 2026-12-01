# module point

from dataclasses import dataclass
import math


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

    # implements +=
    def __iadd__(self, other):
        if type(other) is float:
            self.x += other
            self.y += other
        elif type(other) is tuple and len(other) == 2 and type(other[0]) is float and type(other[1]) is float:
            self.x += other[0]
            self.y += other[1]
        # TODO: other acceptable cases
        else:
            return NotImplemented
        return self

    # def distance(self, other: 'Point') -> float:  # python <3.14
    def distance(self, other: Point) -> float:
        # return math.sqrt(
        #     (self.x - other.x)**2
        #     + (self.y - other.y)**2
        # )
        return math.hypot(
            self.x - other.x,
            self.y - other.y,
        )
