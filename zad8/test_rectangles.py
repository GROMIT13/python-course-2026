from rectangles import Rectangle
from points import Point
import pytest

class TestRectangle:
    @classmethod
    def setup_class(self):
        self.rect1235 = Rectangle(1, 2, 3, 5)
        self.rect_negative = Rectangle(-1, -2, 3, 5)
        self.rect1155 = Rectangle(1,1,5,5)
        self.rect1133 = Rectangle(1,1,3,3)
        self.rect3355 = Rectangle(3,3,5,5)
        self.rect1335 = Rectangle(1,3,3,5)
        self.rect3153 = Rectangle(3,1,5,3)
        self.rect2244 = Rectangle(2,2,4,4)
        self.point12 = Point(1,2)
        self.point35 = Point(3,5)

    def test_init(self):
        pytest.raises(ValueError, lambda: Rectangle(3, 4, 2, 7))
        pytest.raises(ValueError, lambda: Rectangle(3, 4, 5, 3))
        pytest.raises(ValueError, lambda: Rectangle(3, 4, 2, 3))

    def test_str(self):
        assert str(self.rect1235) == "[(1, 2), (3, 5)]"
        assert str(self.rect_negative) == "[(-1, -2), (3, 5)]"

    def test_repr(self):
        assert repr(self.rect1235) == "Rectangle(1, 2, 3, 5)"
        assert repr(self.rect_negative) == "Rectangle(-1, -2, 3, 5)"

    def test_eq(self):
        assert (self.rect1235 == Rectangle(1, 2, 3, 5)) == True
        assert (self.rect1235 == Rectangle(1, 2, 3, 6)) == False
        assert (self.rect1235 == Rectangle(1, 2, 2, 5)) == False

    def test_ne(self):
        assert (self.rect1235 != Rectangle(1, 2, 3, 5)) == False
        assert (self.rect1235 != Rectangle(1, 2, 3, 6)) == True
        assert (self.rect1235 != Rectangle(1, 2, 2, 5)) == True

    def test_center(self):
        assert self.rect1235.center == Point(2, 3.5)
        assert self.rect_negative.center == Point(1, 1.5)

    def test_area(self):
        assert self.rect1235.area() == 6
        assert self.rect_negative.area() == 28

    def test_move(self):
        assert Rectangle(1, 2, 3, 5).move(1, 0) == Rectangle(2, 2, 4, 5)
        assert Rectangle(1, 2, 3, 5).move(0, 1) == Rectangle(1, 3, 3, 6)

    def test_intersection(self):
        assert self.rect1235.intersection(self.rect1335) == Rectangle(1,3,3,5)
        assert self.rect1235.intersection(self.rect3153) == None
        assert self.rect3153.intersection(self.rect2244) == Rectangle(3,2,4,3)

    def test_cover(self):
        assert self.rect1133.cover(self.rect3355) == self.rect1155
        assert self.rect3355.cover(self.rect1133) == self.rect1155
        assert self.rect3355.cover(self.rect3355) == self.rect3355

    def test_make4(self):
        assert self.rect1155.make4() ==(self.rect1335, self.rect3355, self.rect1133, self.rect3153)

    def test_is_rectangle(self):
        pytest.raises(ValueError, lambda: Rectangle._is_rectangle(4))
        pytest.raises(ValueError, lambda: Rectangle._is_rectangle("Rectangle(2, 3, 4, 5)"))
        pytest.raises(ValueError, lambda: Rectangle._is_rectangle("[(2, 3), (4, 5)]"))
        assert Rectangle._is_rectangle(self.rect1235) == None

    def test_coordinate(self):
        assert self.rect1235.left == 1
        assert self.rect1235.right == 3
        assert self.rect1235.top == 5
        assert self.rect1235.bottom == 2

    def test_dimensions(self):
        assert self.rect1235.width == 2
        assert self.rect1235.height == 3

    def test_corners(self) -> None:
        assert self.rect1235.bottomleft == Point(1,2)
        assert self.rect1235.bottomright == Point(3,2)
        assert self.rect1235.topleft == Point(1,5)
        assert self.rect1235.topright == Point(3,5)

    def test_from_points(self):
        assert self.rect1235 == Rectangle.from_points((self.point12,self.point35))
        assert self.rect1235 == Rectangle.from_points([self.point12,self.point35])
