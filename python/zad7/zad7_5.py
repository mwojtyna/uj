import math
from typing import override
import unittest

from points import Point


class Circle:
    def __init__(self, x: float, y: float, radius: float):
        if radius < 0:
            raise ValueError("promień ujemny")
        self.center: Point = Point(x, y)
        self.radius: float = radius

    @override
    def __repr__(self):
        return f"Circle({self.center.x}, {self.center.y}, {self.radius})"

    @override
    def __eq__(self, other: object):
        if not isinstance(other, Circle):
            raise ValueError("other is not a Circle")

        return self.center == other.center and self.radius == other.radius

    @override
    def __ne__(self, other: object):
        if not isinstance(other, Circle):
            raise ValueError("other is not a Circle")

        return not self.__eq__(other)

    def area(self):
        return math.pi * self.radius**2

    def move(self, x: float, y: float):
        self.center = Point(self.center.x + x, self.center.y + y)

    def cover(self, other: Circle):
        delta = other.center - self.center
        distance = delta.length()

        # Jeden z okręgów już zawiera drugi (także gdy środki się pokrywają).
        if distance + other.radius <= self.radius:
            return Circle(self.center.x, self.center.y, self.radius)
        if distance + self.radius <= other.radius:
            return Circle(other.center.x, other.center.y, other.radius)

        # Nowy środek leży na prostej łączącej oba środki
        newRadius = (distance + self.radius + other.radius) / 2
        # fraction = o ile trzeba przesunąć środek z self do środka nowego okręgu
        fraction = (newRadius - self.radius) / distance
        newCenter = self.center + Point(delta.x * fraction, delta.y * fraction)
        return Circle(newCenter.x, newCenter.y, newRadius)


class TestCircle(unittest.TestCase):
    def test_repr(self):
        self.assertEqual(repr(Circle(1, -2, 3)), "Circle(1, -2, 3)")

    def test_equality(self):
        self.assertEqual(Circle(1, 2, 3), Circle(1, 2, 3))
        self.assertNotEqual(Circle(1, 2, 3), Circle(1, 2, 4))

    def test_equality_rejects_non_circle(self):
        circle = Circle(1, 2, 3)
        with self.assertRaisesRegex(ValueError, "other is not a Circle"):
            _ = circle == object()

    def test_inequality_rejects_non_circle(self):
        circle = Circle(1, 2, 3)
        with self.assertRaisesRegex(ValueError, "other is not a Circle"):
            _ = circle != object()

    def test_negative_radius(self):
        with self.assertRaisesRegex(ValueError, "promień ujemny"):
            _ = Circle(0, 0, -1)

    def test_area(self):
        self.assertAlmostEqual(Circle(0, 0, 2).area(), 4 * math.pi)

    def test_move(self):
        circle = Circle(1, 2, 3)
        circle.move(-2, 4)
        self.assertEqual(circle, Circle(-1, 6, 3))

    def test_cover_disjoint_circles(self):
        self.assertEqual(Circle(0, 0, 1).cover(Circle(4, 0, 1)), Circle(2, 0, 3))

    def test_cover_contained_circle(self):
        self.assertEqual(Circle(0, 0, 5).cover(Circle(1, 0, 1)), Circle(0, 0, 5))


if __name__ == "__main__":
    _ = unittest.main()
