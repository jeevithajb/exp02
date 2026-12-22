import unittest

def add(a, b):
    return a + b

def sub(a, b):
    return a - b

def mul(a, b):
    return a * b

class TestApp(unittest.TestCase):

    def test_add(self):
        self.assertEqual(add(200, 40), 240)

    def test_sub(self):
        self.assertEqual(sub(20, 100), -80)

    def test_mul(self):
        self.assertEqual(mul(9, 4), 36)

if __name__ == "__main__":
    print("Calculator Application")
    print("Addition:", add(200, 40))
    print("Subtraction:", sub(20, 100))
    print("Multiplication:", mul(9, 4))
