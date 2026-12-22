import unittest

def add(a,b):
    return a+b

def sub(a,b):
    return a-b

def mul(a,b):
    return a*b

class TestApp(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(200,40),50)

    def test_sub(self):
        self.assertEqual(sub(20,100),100)

    def test_mul(self):
        self.assertEqual(mul(9,4),10)

if __name__ == "__main__":
    print("Calculator")
    print(add(10,20))
    print(sub(20,10))
    print(mul(5,4))
