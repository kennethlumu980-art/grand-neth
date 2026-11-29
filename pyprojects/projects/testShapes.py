from shapes import areaOfCircle ,areaOfRectangle
import pytest
 
 
 
 
def test_areaOfCircle():
    assert areaOfCircle(2) == 12.566370614359172
    assert areaOfCircle(0) == 0.0
    assert areaOfCircle(1) == 3.141592653589793

def test_areaOfRectangle():
    assert areaOfRectangle(2, 3) == 6
    assert areaOfRectangle(0, 0) == 0
    assert areaOfRectangle(1, 1) == 1

