from dataclasses import dataclass, field

from geometry.form import Form
from geometry.point import Point

@dataclass
class Circle(Form):
    # center: Point = field(default_factory=Point, repr=False)
    center: Point = field(default_factory=Point)

    radius: float = 1.0

    def __str__(self) -> str:
        displayed_name = super().__str__()
        return f"{displayed_name}<c: {self.center}, r: {self.radius}>"