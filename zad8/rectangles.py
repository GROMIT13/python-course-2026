from points import Point


class Rectangle:
    """Klasa reprezentująca prostokąt na płaszczyźnie."""

    def __init__(self, x1, y1, x2, y2):
        if x1 >= x2:
            raise ValueError("box can't have negative width")
        if y1 >= y2:
            raise ValueError("box can't have negative height")

        self.pt1 = Point(x1, y1)
        self.pt2 = Point(x2, y2)

    def __str__(self):  # "[(x1, y1), (x2, y2)]"
        return f"[({self.pt1.x}, {self.pt1.y}), ({self.pt2.x}, {self.pt2.y})]"

    def __repr__(self):  # "Rectangle(x1, y1, x2, y2)"
        return f"Rectangle({self.pt1.x}, {self.pt1.y}, {self.pt2.x}, {self.pt2.y})"

    def __eq__(self, other):  # obsługa rect1 == rect2
        Rectangle._is_rectangle(other)
        return self.pt1 == other.pt1 and self.pt2 == other.pt2

    def __ne__(self, other):  # obsługa rect1 != rect2
        Rectangle._is_rectangle(other)
        return not self == other

    @property
    def center(self):  # zwraca środek prostokąta
        return Point((self.pt2.x + self.pt1.x) / 2, (self.pt2.y + self.pt1.y) / 2)

    def area(self):  # pole powierzchni
        width = self.pt2.x - self.pt1.x
        height = self.pt2.y - self.pt1.y
        return width * height

    def move(self, x, y):  # przesunięcie o (x, y)
        self.pt1.x += x
        self.pt1.y += y
        self.pt2.x += x
        self.pt2.y += y
        return self

    def intersection(self, other):  # część wspólna prostokątów
        Rectangle._is_rectangle(other)
        range_x = [max(self.pt1.x, other.pt1.x), min(self.pt2.x, other.pt2.x)]
        range_y = [max(self.pt1.y, other.pt1.y), min(self.pt2.y, other.pt2.y)]
        if range_x[1] <= range_x[0] or range_y[1] <= range_y[0]:
            return None

        return Rectangle(range_x[0], range_y[0], range_x[1], range_y[1])

    def cover(self, other):  # prostąkąt nakrywający oba
        Rectangle._is_rectangle(other)
        x1 = min(self.pt1.x, other.pt1.x)
        y1 = min(self.pt1.y, other.pt1.y)
        x2 = max(self.pt2.x, other.pt2.x)
        y2 = max(self.pt2.y, other.pt2.y)
        return Rectangle(x1, y1, x2, y2)

    def make4(self):  # zwraca krotkę czterech mniejszych
        center = self.center
        r1 = Rectangle(self.pt1.x, center.y, center.x, self.pt2.y)
        r2 = Rectangle(center.x, center.y, self.pt2.x, self.pt2.y)
        r3 = Rectangle(self.pt1.x, self.pt1.y, center.x, center.y)
        r4 = Rectangle(center.x, self.pt1.y, self.pt2.x, center.y)
        return (r1, r2, r3, r4)
        # A-------B   po podziale  A---+---B
        # |       |                |r1 |r2 |
        # |       |                +---+---+
        # |       |                |r3 |r4 |
        # D-------C                D---+---C

    @staticmethod
    def _is_rectangle(obj):
        if not isinstance(obj, Rectangle):
            raise ValueError(f"Expected Rectangle type got {type(obj).__name__}")

    @classmethod
    def from_points(cls,points):
        return cls(points[0].x, points[0].y, points[1].x, points[1].y);

    @property
    def top(self):
        return self.pt2.y

    @property
    def left(self):
        return self.pt1.x

    @property
    def bottom(self):
        return self.pt1.y

    @property
    def right(self):
        return self.pt2.x

    @property
    def width(self):
        return self.pt2.x - self.pt1.x

    @property
    def height(self):
        return self.pt2.y - self.pt1.y

    @property
    def topleft(self):
        return Point(self.pt1.x,self.pt2.y)

    @property
    def bottomleft(self):
        return self.pt1

    @property
    def topright(self):
        return self.pt2

    @property
    def bottomright(self):
        return Point(self.pt2.x, self.pt1.y)
