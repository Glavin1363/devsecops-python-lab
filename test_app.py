
import unittest

from app import add_numbers
from app import subtract_numbers
from app import multiply_numbers

class TestApplication(unittest.TestCase):

    def test_addition(self):
        self.assertEqual(add_numbers(10, 20), 30)

    def test_subtraction(self):
        self.assertEqual(subtract_numbers(20, 10), 10)

    def test_multiplication(self):
        self.assertEqual(multiply_numbers(5, 4), 20)

if __name__ == "__main__":
    unittest.main()
