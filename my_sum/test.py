import unittest

from __init__ import sum


class TestSum(unittest.TestCase):
    def test_list_int(self):
        """
        Test that it can sum a list of integers
        """
        data = [1, 2, 3, 4, 10, 44]
        result = sum(data)
        self.assertEqual(result, 64)

if __name__ == "__main__":
    unittest.main()
    unittest.main()
