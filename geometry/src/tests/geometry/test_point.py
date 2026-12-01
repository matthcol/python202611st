
import pytest

from geometry.point import Point

@pytest.fixture
def default_point():
    return Point()

@pytest.fixture
def point_a():
    return Point(name='A', x=2.5, y=4.75)

def test_point_init_all_defaults(default_point: Point):
    assert 0.0 == default_point.x
    assert 0.0 == default_point.y
    assert default_point.name is None

def test_point_init_all_params(point_a: Point):
    assert 'A' == point_a.name
    assert 2.5 == point_a.x
    assert 4.75 == point_a.y

# TODO: other test cases for __init__

@pytest.mark.parametrize(
        "x1, y1, x2, y2, expected_distance, margin",
        [
            (1.5, 3.25, 1.5, 3.25, 0.0, 0.0),
            (1.5, 3.25, 4.5, 7.25, 5.0, 0.0),
            (1.5E60, 3.25E60, 4.5E60, 7.25E60, 5.0E60, 1E-15),
            (1.5E-60, 3.25E-60, 4.5E-60, 7.25E-60, 5.0E-60, 0.0),
            (1.5E300, 3.25E300, 4.5E300, 7.25E300, 5.0E300, 1E-15),
            (1.5E-300, 3.25E-300, 4.5E-300, 7.25E-300, 5.0E-300, 1E-15),
        ],
        ids=[
            "identical",
            "triangle 3-4-5",
            "triangle 3-4-5 E60",
            "triangle 3-4-5 E-60",
            "triangle 3-4-5 E300",
            "triangle 3-4-5 E-300",
        ]
)
def test_point_distance(x1, y1, x2, y2, expected_distance, margin):
    p1 = Point(x=x1, y=y1, name='A')
    p2 = Point(x=x2, y=y2, name='B')
    actual_distance = p1.distance(p2)
    assert expected_distance == pytest.approx(actual_distance, rel=margin)
    actual_distance = p2.distance(p1)
    assert expected_distance == pytest.approx(actual_distance, rel=margin)