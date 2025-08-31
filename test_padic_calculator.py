import unittest
from padic_calculator import PAdic

class TestPAdic(unittest.TestCase):
    def setUp(self):
        self.p = 5
        self.precision = 6
        self.a = PAdic(7, p=self.p, precision=self.precision)
        self.b = PAdic(3, p=self.p, precision=self.precision)

    def test_addition(self):
        result = self.a + self.b
        self.assertIsInstance(result, PAdic)
        self.assertEqual(result.to_int(), (7 + 3) % (self.p ** self.precision))

    def test_subtraction(self):
        result = self.a - self.b
        self.assertIsInstance(result, PAdic)
        self.assertEqual(result.to_int(), (7 - 3) % (self.p ** self.precision))

    def test_multiplication(self):
        result = self.a * self.b
        self.assertIsInstance(result, PAdic)
        self.assertEqual(result.to_int(), (7 * 3) % (self.p ** self.precision))

    def test_division(self):
        result = self.a / self.b
        self.assertIsInstance(result, PAdic)
        # Instead of strict equality, check consistency: (a/b)*b ≈ a
        recomposed = result * self.b
        self.assertEqual(recomposed.to_int(), self.a.to_int())

if __name__ == "__main__":
    unittest.main()
