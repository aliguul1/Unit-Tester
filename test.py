import unittest

from main import find_min_max   # adjust import


class TestFindMinMax(unittest.TestCase):

    def test_empty_list(self):
        self.assertFalse(find_min_max([]))

    def test_single_element(self):
        self.assertEqual(find_min_max([5]), (5, 5))

    def test_duplicate_numbers(self):
        self.assertEqual(find_min_max([2, 2, 2]), (2, 2))

    def test_floats(self):
        self.assertEqual(find_min_max([1.5, 2.3, -0.5]), (-0.5, 2.3))

    def test_large_list(self):
        nums = list(range(1, 10001))
        self.assertEqual(find_min_max(nums), (1, 10000))

    def test_list_with_zero(self):
        self.assertEqual(find_min_max([0, -1, 5]), (-1, 5))

    def test_wrong_datatype(self):
        self.assertIsNone(find_min_max("not a list"))

    def test_mixed_types(self):
        self.assertFalse(find_min_max([1, "a", 3]))

    # 🔥 Additional Edge Cases

    def test_all_negative_numbers(self):
        self.assertEqual(find_min_max([-5, -10, -3]), (-10, -3))

    def test_boolean_values(self):
        self.assertEqual(find_min_max([True, False]), (False, True))

    def test_none_inside_list(self):
        self.assertFalse(find_min_max([1, None, 3]))

    def test_nested_list(self):
        self.assertFalse(find_min_max([1, [2], 3]))


if __name__ == "__main__":
    unittest.main()
