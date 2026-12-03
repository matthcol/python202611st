import pytest

from geometry.circle import Circle
from geometry.point import Point


@pytest.fixture
def point_a():
    return Point(name="A", x=1.0, y=2.0)

@pytest.fixture
def circle_c(point_a):
    return Circle(
        name="C", 
        center=point_a, 
        radius=10.0
    )