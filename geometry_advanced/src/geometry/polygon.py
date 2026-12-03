from dataclasses import dataclass, field
from typing import override

from geometry.form import Form
from geometry.mesurable import Mesurable2D
from geometry.point import Point


@dataclass
class Polygon(Form, Mesurable2D):

    vertices: list[Point] = field(default_factory=list)

    # TODO: improve __str__

    def order(self) -> int:
        return len(self.vertices)

    @override
    def translate(self, delta_x: float, delta_y: float) -> None:
        for v in self.vertices:
            v.translate(delta_x, delta_y)

    @override
    def area(self) -> float:
        res = 0.0
        for i, v in enumerate(self.vertices):
            next_v = self.vertices[(i + 1) % self.order()]
            res += v.x * next_v.y - next_v.x * v.y
        return abs(res) / 2


    @override
    def perimeter(self) -> float:
        res = 0.0
        for i, v in enumerate(self.vertices):
            next_v = self.vertices[(i + 1) % self.order()]
            res += v.distance(next_v)
        return res