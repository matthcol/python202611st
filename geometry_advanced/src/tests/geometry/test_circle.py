

from geometry.circle import Circle
from geometry.point import Point


def test_circle_init_default():
    circle = Circle()
    assert Point() == circle.center
    assert 1.0 == circle.radius
    assert circle.name is None

def test_circle_init_all(circle_c, point_a):
    assert point_a == circle_c.center
    assert 10.0 == circle_c.radius
    assert "C" == circle_c.name

def test_circle_diameter(circle_c: Circle):
    assert 20.0 == circle_c.diameter()