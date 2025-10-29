from src.main import sum, is_greater_than, login
def test_sum():
    assert sum(2, 3) == 5
    assert sum(-1, 1) == 0

def test_is_greater_than():
    assert is_greater_than(5, 3) 
    assert not is_greater_than(2, 4) 

def test_login_pass():
    login_passes = login("admin", "secret")
    assert login_passes

def test_login_fail():
    login_fail = login("administrator", "secret2")
    assert not login_fail
#Decorador de pytetest para parametrizar
import pytest
@pytest.mark.parametrize(
    "input_x, input_y, expected",#Lista de tuplas con parametros
    [
        (2, 3, 5),
        (-1,sum(3,2), 4),
        (sum(12,3), 4, 19),
        (100, 200, sum(100,200)),
    ]
)
def test_sum_with_parameters(input_x,input_y, expected):
    assert sum(input_x,input_y) == expected
    