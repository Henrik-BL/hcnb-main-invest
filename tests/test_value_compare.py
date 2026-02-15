import unittest

from src.value_compare import ValueCompare


class TestValueCompare(unittest.TestCase):

    def test_null_and_equal_scenarios(self):
        self.assertIsNone(ValueCompare.compare_values(None, None, True, False))
        self.assertFalse(ValueCompare.compare_values(None, 5.0, True, False))
        self.assertTrue(ValueCompare.compare_values(5.0, None, True, False))
        self.assertIsNone(ValueCompare.compare_values(10.0, 10.0, True, True))

    def test_standard_comparison(self):
        self.assertTrue(ValueCompare.compare_values(20.0, 10.0, True, False))
        self.assertTrue(ValueCompare.compare_values(5.0, 15.0, False, False))
        self.assertTrue(ValueCompare.compare_values(-5.0, -10.0, True, False))
        self.assertTrue(ValueCompare.compare_values(-5.0, -2.0, False, False))

    def test_negative_is_worse_logic(self):
        self.assertTrue(ValueCompare.compare_values(5.0, -10.0, False, True))
        self.assertFalse(ValueCompare.compare_values(-10.0, 5.0, False, True))
        self.assertTrue(ValueCompare.compare_values(1.0, -100.0, True, True))
        self.assertTrue(ValueCompare.compare_values(-5.0, -20.0, True, True))
        self.assertTrue(ValueCompare.compare_values(-20.0, -5.0, False, True))

    def test_zero_handling(self):
        self.assertTrue(ValueCompare.compare_values(0.0, -5.0, False, True))
        self.assertFalse(ValueCompare.compare_values(0.0, 5.0, True, True))


if __name__ == '__main__':
    unittest.main()