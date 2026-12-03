
import pytest

from geometry.circle import Circle
from geometry.point import Point
from geometry.polygon import Polygon

def test_circle_area(circle_c: Circle):
    actual_area = circle_c.area()
    assert 314.1592653589793 == pytest.approx(actual_area)

def test_circle_perimeter(circle_c):
    actual_perimeter = circle_c.perimeter()
    assert 62.83185307179586 == pytest.approx(actual_perimeter)

@pytest.mark.parametrize(
        "coords, expected_area",
        [
            ([(1.5, 3.75), (1.5, 6.75), (5.5, 6.75)], 6.0),
            ([(1.0, 6.0), (3.0, 1.0), (7.0, 2.0), (4.0, 4.0), (8.0, 5.0)], 16.5),
        ],
        ids=[
            "triangle 3-4-5",
            "triangle wiki shoelace",
        ]
)
def test_polygon_area(coords: list[tuple[float, float]], expected_area: float):
    polygon = Polygon(vertices=[Point(x=x, y=y) for x, y in coords])
    assert expected_area == polygon.area()


@pytest.mark.parametrize(
        "coords, expected_perimeter",
        [
            ([(1.5, 3.75), (1.5, 6.75), (5.5, 6.75)], 12.0),
            ([(1.0, 6.0), (3.0, 1.0), (7.0, 2.0), (4.0, 4.0), (8.0, 5.0)], 24.30799514569929),
        ],
        ids=[
            "triangle 3-4-5",
            "triangle wiki shoelace",
        ]
)
def test_polygon_perimeter(coords: list[tuple[float, float]], expected_perimeter: float):
    polygon = Polygon(vertices=[Point(x=x, y=y) for x, y in coords])
    assert expected_perimeter == pytest.approx(polygon.perimeter())
