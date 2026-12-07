import unittest
import math

import circle
import square
import rectangle
import triangle


class CircleTestCase(unittest.TestCase):
    def test_area(self):
        self.assertAlmostEqual(circle.area(5), math.pi * 25)

    def test_perimeter(self):
        self.assertAlmostEqual(circle.perimeter(5), 2 * math.pi * 5)

    def test_zero_radius(self):
        self.assertEqual(circle.area(0), 0)
        self.assertEqual(circle.perimeter(0), 0)

    def test_negative_radius(self):
        with self.assertRaises(ValueError):
            circle.area(-1)


class SquareTestCase(unittest.TestCase):
    def test_area(self):
        self.assertEqual(square.area(4), 16)

    def test_perimeter(self):
        self.assertEqual(square.perimeter(4), 16)

    def test_zero_side(self):
        self.assertEqual(square.area(0), 0)

    def test_negative_side(self):
        with self.assertRaises(ValueError):
            square.area(-3)


class RectangleTestCase(unittest.TestCase):
    def test_zero_mul(self):
        self.assertEqual(rectangle.area(10, 0), 0)

    def test_square_mul(self):
        self.assertEqual(rectangle.area(10, 10), 100)

    def test_perimeter(self):
        self.assertEqual(rectangle.perimeter(3, 5), 16)

    def test_negative_side(self):
        with self.assertRaises(ValueError):
            rectangle.area(-2, 5)


class TriangleTestCase(unittest.TestCase):
    def test_area(self):
        self.assertAlmostEqual(triangle.area(3, 4, 5), 6.0)

    def test_perimeter(self):
        self.assertEqual(triangle.perimeter(3, 4, 5), 12)

    def test_invalid_triangle(self):
        with self.assertRaises(ValueError):
            triangle.area(1, 2, 10)


if __name__ == "__main__":
    unittest.main()