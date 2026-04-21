from my_functions import add, subtract, multiply

def test_add():
  assert add(2, 3) == 5
  assert add(0, 0) == 0
  assert add(-1, 1) == 0

def test_subtract():
  assert subtract(10, 5) == 5
  assert subtract(0, 0) == 0

def test_multiply():
  assert multiply(3, 4) == 12
  assert multiply(0, 5) == 0
