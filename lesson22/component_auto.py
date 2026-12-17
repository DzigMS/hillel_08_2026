import pytest

from utils import div


def check_numbers(f_n, s_n):
    if s_n == 0:
        pytest.fail("second number could not be a 0")

@pytest.mark.smoke
@pytest.mark.regression
@pytest.mark.parametrize('first, second, expected', [(20, 10, 2), (30, 10, 3), (30, 0, 0)])
def divide_not_zero_tc(first, second, expected):
    check_numbers(first, second)

    actual = div(first, second)
    assert expected == actual


class NumbersTest:
    def test_tc(self):
        assert True