import unittest
import math
import numbers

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









class CircleUnexpectedInputTestCase(unittest.TestCase):
    def test_string_radius(self):
        with self.assertRaises((TypeError, ValueError)):
            circle.area("5")

    def test_empty_string_radius(self):
        with self.assertRaises((TypeError, ValueError)):
            circle.perimeter("")

    def test_symbol_radius(self):
        with self.assertRaises((TypeError, ValueError)):
            circle.area("a")

    def test_none_radius(self):
        with self.assertRaises((TypeError, ValueError)):
            circle.area(None)

    def test_bool_radius(self):
        with self.assertRaises((TypeError, ValueError)):
            circle.area(True)

    def test_nan_radius(self):
        with self.assertRaises((TypeError, ValueError)):
            circle.area(float("nan"))

    def test_inf_radius(self):
        with self.assertRaises((TypeError, ValueError)):
            circle.area(float("inf"))

    def test_complex_radius(self):
        with self.assertRaises((TypeError, ValueError)):
            circle.area(1 + 2j)

    def test_list_radius(self):
        with self.assertRaises((TypeError, ValueError)):
            circle.area([3])

    def test_very_large_radius(self):
        try:
            res = circle.area(10**200)
        except (OverflowError, ValueError):
            return
        self.assertIsInstance(res, float)









class SquareUnexpectedInputTestCase(unittest.TestCase):
    def test_string_side(self):
        with self.assertRaises((TypeError, ValueError)):
            square.area("5")

    def test_symbol_side(self):
        with self.assertRaises((TypeError, ValueError)):
            square.perimeter("a")

    def test_none_side(self):
        with self.assertRaises((TypeError, ValueError)):
            square.area(None)

    def test_bool_side(self):
        with self.assertRaises((TypeError, ValueError)):
            square.area(True)

    def test_list_side(self):
        with self.assertRaises((TypeError, ValueError)):
            square.area([3])

    def test_tuple_side(self):
        with self.assertRaises((TypeError, ValueError)):
            square.perimeter((3,))

    def test_dict_side(self):
        with self.assertRaises((TypeError, ValueError)):
            square.area({})

    def test_complex_side(self):
        with self.assertRaises((TypeError, ValueError)):
            square.area(1 + 2j)

    def test_nan_side(self):
        with self.assertRaises((TypeError, ValueError)):
            square.area(float("nan"))

    def test_float_side_ok(self):
        res = square.area(2.5)
        self.assertAlmostEqual(res, 6.25)









class RectangleUnexpectedInputTestCase(unittest.TestCase):
    def test_string_sides(self):
        with self.assertRaises((TypeError, ValueError)):
            rectangle.area("3", "4")

    def test_mixed_string_number(self):
        with self.assertRaises((TypeError, ValueError)):
            rectangle.area("3", 4)

    def test_symbol_side(self):
        with self.assertRaises((TypeError, ValueError)):
            rectangle.perimeter("a", 4)

    def test_none_side(self):
        with self.assertRaises((TypeError, ValueError)):
            rectangle.area(None, 4)

    def test_bool_side(self):
        with self.assertRaises((TypeError, ValueError)):
            rectangle.area(True, True)

    def test_list_side(self):
        with self.assertRaises((TypeError, ValueError)):
            rectangle.area([3], 4)

    def test_dict_side(self):
        with self.assertRaises((TypeError, ValueError)):
            rectangle.perimeter({}, 4)

    def test_complex_side(self):
        with self.assertRaises((TypeError, ValueError)):
            rectangle.area(1 + 2j, 4)

    def test_float_sides_ok(self):
        res = rectangle.area(2.5, 4.0)
        self.assertAlmostEqual(res, 10.0)

    def test_nan_side(self):
        with self.assertRaises((TypeError, ValueError)):
            rectangle.area(float("nan"), 4)









class TriangleUnexpectedInputTestCase(unittest.TestCase):
    def test_string_sides(self):
        with self.assertRaises((TypeError, ValueError)):
            triangle.area("3", "4", "5")

    def test_symbol_side(self):
        with self.assertRaises((TypeError, ValueError)):
            triangle.perimeter("a", 4, 5)

    def test_none_side(self):
        with self.assertRaises((TypeError, ValueError)):
            triangle.area(None, 4, 5)

    def test_bool_side(self):
        with self.assertRaises((TypeError, ValueError)):
            triangle.area(True, True, True)

    def test_list_side(self):
        with self.assertRaises((TypeError, ValueError)):
            triangle.area([3], 4, 5)

    def test_complex_side(self):
        with self.assertRaises((TypeError, ValueError)):
            triangle.area(1 + 2j, 4, 5)

    def test_float_sides_ok(self):
        res = triangle.area(3.0, 4.0, 5.0)
        self.assertAlmostEqual(res, 6.0)

    def test_nan_side(self):
        with self.assertRaises((TypeError, ValueError)):
            triangle.area(float("nan"), 4, 5)

    def test_zero_sides(self):
        with self.assertRaises((TypeError, ValueError)):
            triangle.area(0, 0, 0)


if __name__ == "__main__":
    unittest.main()