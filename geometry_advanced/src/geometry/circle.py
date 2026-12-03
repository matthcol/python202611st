from dataclasses import dataclass, field
import math
from typing import override

from geometry.form import Form
from geometry.mesurable import Mesurable2D
from geometry.point import Point

@dataclass
class Circle(Form, Mesurable2D):
    # center: Point = field(default_factory=Point, repr=False)
    center: Point = field(default_factory=Point)

    radius: float = 1.0

    def __str__(self) -> str:
        displayed_name = super().__str__()
        return f"{displayed_name}<c: {self.center}, r: {self.radius}>"

    @override
    def translate(self, delta_x: float, delta_y: float) -> None:
        return self.center.translate(delta_x, delta_y)

    @override
    def area(self) -> float:
        return math.pi * self.radius**2

    @override
    def perimeter(self) -> float:
        return 2 * math.pi * self.radius

    def diameter(self) -> float: ...
    