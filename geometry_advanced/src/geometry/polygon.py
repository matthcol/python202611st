from dataclasses import dataclass, field
from typing import override

from geometry.form import Form
from geometry.mesurable import Mesurable2D
from geometry.point import Point


@dataclass
class Polygon(Form, Mesurable2D):

    vertices: list[Point] = field(default_factory=list)

    # TODO: improve __str__

    @override
    def translate(self, delta_x: float, delta_y: float) -> None:
        for v in self.vertices:
            v.translate(delta_x, delta_y)

    @override
    def area(self) -> float:
        # TODO
        return 0.0

    @override
    def perimeter(self) -> float:
        # TODO
        return 0.0