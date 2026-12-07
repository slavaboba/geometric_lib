import unittest
import math
import numbers

import circle
import square
import rectangle
import triangle


# ===========================================================================
# Вспомогательная проверка: результат должен быть вещественным числом
# ===========================================================================
def assert_is_real_number(testcase, value):
    testcase.assertIsInstance(value, numbers.Real)
    testcase.assertFalse(isinstance(value, bool))


# ===========================================================================
# БАЗОВЫЕ ТЕСТЫ
# ===========================================================================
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


# ===========================================================================
# НЕОЖИДАННЫЕ ВХОДЫ: Circle
# ===========================================================================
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


# ===========================================================================
# НЕОЖИДАННЫЕ ВХОДЫ: Square
# ===========================================================================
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
        assert_is_real_number(self, res)
        self.assertAlmostEqual(res, 6.25)


# ===========================================================================
# НЕОЖИДАННЫЕ ВХОДЫ: Rectangle
# ===========================================================================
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
        assert_is_real_number(self, res)
        self.assertAlmostEqual(res, 10.0)

    def test_nan_side(self):
        with self.assertRaises((TypeError, ValueError)):
            rectangle.area(float("nan"), 4)


# ===========================================================================
# НЕОЖИДАННЫЕ ВХОДЫ: Triangle
# ===========================================================================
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
        assert_is_real_number(self, res)
        self.assertAlmostEqual(res, 6.0)

    def test_nan_side(self):
        with self.assertRaises((TypeError, ValueError)):
            triangle.area(float("nan"), 4, 5)

    def test_zero_sides(self):
        with self.assertRaises((TypeError, ValueError)):
            triangle.area(0, 0, 0)


# ===========================================================================
# Раннер с чистым выводом: без скобок, без дублей
# ===========================================================================
class CleanResult(unittest.TextTestResult):
    def _short(self, test):
        try:
            return test.id().split(".")[-1]
        except Exception:
            return str(test)

    def _silent_super(self, method_name, *args):
        """Вызвать базовый метод, подавив его печать (но сохранив счётчики)."""
        old_show_all = self.showAll
        old_dots = self.dots
        self.showAll = False
        self.dots = 0
        try:
            getattr(super(), method_name)(*args)
        finally:
            self.showAll = old_show_all
            self.dots = old_dots

    def _print_failure_header(self, label, test):
        self.stream.writeln(f"{label}: {self._short(test)}")
        self.stream.writeln("-" * 70)

    def addSuccess(self, test):
        self._silent_super("addSuccess", test)
        self.stream.writeln(f"{self._short(test)} ... ok")

    def addFailure(self, test, err):
        self._silent_super("addFailure", test, err)
        self.stream.writeln(f"{self._short(test)} ... FAIL")

    def addError(self, test, err):
        self._silent_super("addError", test, err)
        self.stream.writeln(f"{self._short(test)} ... ERROR")

    def addSkip(self, test, reason):
        self._silent_super("addSkip", test, reason)
        self.stream.writeln(f"{self._short(test)} ... skipped")

    def printFailures(self):
        if not self.failures:
            return
        self.stream.writeln("=" * 70)
        for test, err in self.failures:
            self._print_failure_header("FAIL", test)
            self.stream.writeln(err)
        self.stream.writeln()

    def printErrors(self):
        if not self.errors:
            return
        self.stream.writeln("=" * 70)
        for test, err in self.errors:
            self._print_failure_header("ERROR", test)
            self.stream.writeln(err)
        self.stream.writeln()


if __name__ == "__main__":
    loader = unittest.TestLoader()
    suite = loader.loadTestsFromModule(__import__(__name__))
    runner = unittest.TextTestRunner(resultclass=CleanResult, verbosity=2)
    result = runner.run(suite)
    raise SystemExit(0 if result.wasSuccessful() else 1)