from points import Point


class Rectangle:
    def __init__(self, x1, y1, x2, y2):
        self.bottom_left = Point(x1, y1)
        self.top_right = Point(x2, y2)

    def __str__(self) -> str:
        return f"[{self.bottom_left}, {self.top_right}]"

    def __repr__(self) -> str:
        return f"Rectangle({self.bottom_left.x}, {self.bottom_left.y}, {self.top_right.x}, {self.top_right.y})"

    def __eq__(self, other) -> bool:
        if not isinstance(other, Rectangle):
            return NotImplemented
        return (
            self.bottom_left == other.bottom_left and self.top_right == other.top_right
        )

    def __ne__(self, other) -> bool:
        return not self == other

    @property
    def top(self) -> float:
        return self.top_right.y

    @property
    def left(self) -> float:
        return self.bottom_left.x

    @property
    def bottom(self) -> float:
        return self.bottom_left.y

    @property
    def right(self) -> float:
        return self.top_right.x

    @property
    def width(self) -> float:
        return self.right - self.left

    @property
    def height(self) -> float:
        return self.top - self.bottom

    @property
    def topleft(self) -> Point:
        return Point(self.left, self.top)

    @property
    def bottomleft(self) -> Point:
        return Point(self.left, self.bottom)

    @property
    def topright(self) -> Point:
        return Point(self.right, self.top)

    @property
    def bottomright(self) -> Point:
        return Point(self.right, self.bottom)

    @property
    def center(self) -> Point:
        """Zwraca środek prostokąta jako obiekt Point."""
        x = (self.bottom_left.x + self.top_right.x) / 2
        y = (self.bottom_left.y + self.top_right.y) / 2
        return Point(x, y)

    @property
    def area(self) -> float:
        return (self.top_right.x - self.bottom_left.x) * (
            self.top_right.y - self.bottom_left.y
        )

    def move(self, x: float, y: float):
        """Przesuwa oba wierzchołki o wektor (x, y)."""
        self.bottom_left = Point(self.bottom_left.x + x, self.bottom_left.y + y)
        self.top_right = Point(self.top_right.x + x, self.top_right.y + y)

    def from_points(bottom_left: Point, top_right: Point) -> Rectangle:
        return Rectangle(bottom_left.x, bottom_left.y, top_right.x, top_right.y)
