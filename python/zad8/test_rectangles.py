import unittest

from points import Point
from rectangles import Rectangle


class TestRectangle(unittest.TestCase):
    def test_string_representations(self):
        rectangle = Rectangle(1, 2, 5, 8)
        self.assertEqual(str(rectangle), "[(1, 2), (5, 8)]")
        self.assertEqual(repr(rectangle), "Rectangle(1, 2, 5, 8)")

    def test_equality(self):
        self.assertEqual(Rectangle(1, 2, 5, 8), Rectangle(1, 2, 5, 8))
        self.assertNotEqual(Rectangle(1, 2, 5, 8), Rectangle(1, 2, 6, 8))

    def test_center_and_area(self):
        rectangle = Rectangle(1, 2, 5, 8)
        self.assertEqual(rectangle.center, Point(3, 5))
        self.assertEqual(rectangle.area, 24)

    def test_edge_and_size_properties(self):
        rectangle = Rectangle(1, 2, 5, 8)

        self.assertEqual(rectangle.top, 8)
        self.assertEqual(rectangle.left, 1)
        self.assertEqual(rectangle.bottom, 2)
        self.assertEqual(rectangle.right, 5)
        self.assertEqual(rectangle.width, 4)
        self.assertEqual(rectangle.height, 6)

    def test_corner_properties(self):
        rectangle = Rectangle(1, 2, 5, 8)

        self.assertEqual(rectangle.topleft, Point(1, 8))
        self.assertEqual(rectangle.bottomleft, Point(1, 2))
        self.assertEqual(rectangle.topright, Point(5, 8))
        self.assertEqual(rectangle.bottomright, Point(5, 2))

    def test_move(self):
        rectangle = Rectangle(1, 2, 5, 8)
        rectangle.move(-2, 3)
        self.assertEqual(rectangle, Rectangle(-1, 5, 3, 11))

    def test_from_points(self):
        bottom_left = Point(1, 2)
        top_right = Point(5, 8)

        self.assertEqual(
            Rectangle.from_points(bottom_left, top_right),
            Rectangle(1, 2, 5, 8),
        )


if __name__ == "__main__":
    unittest.main()
