from calculator import add, subtract, multiply, divide, modulus, circleArea
# Arrange, Act, Assert

def test_add():
    assert add(2,3)==5

def test_subtract():
    assert subtract(8,2)==6

def test_multiply():
    assert multiply(7,3)==21

def test_divide():
    assert divide(6,2)==3

def test_modulus():
    assert modulus(4,0)=="Error"
    assert modulus(9,8)==1

def test_divide_uneven():
    assert divide(5,2)==2.5

def test_circleArea():
    assert circleArea(-4) == "Error"
    assert 28<circleArea(3)<29