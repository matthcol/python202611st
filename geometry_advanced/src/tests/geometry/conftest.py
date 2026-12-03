import pytest

from geometry.circle import Circle


@pytest.fixture
def circle_c():
    return Circle(name="C", radius=10.0)