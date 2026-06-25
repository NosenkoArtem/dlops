import pytest

from examples import Exchanger
from examples import sum_func

@pytest.mark.parametrize("a,b, result", [(1, 0, 1), (0, 0, 0), (-1, 3, 2)])
def test_sum(a, b, result):
    assert sum_func(a, b) == result


def test_exchanger_work(exchanger: Exchanger, default_rate: int):
    exchanger.exchange(default_rate)

def test_exchanger_on_positive(exchanger: Exchanger, default_rate: int):
    assert exchanger.exchange(10) == default_rate * 10

@pytest.mark.skip(reason="to do in 2025")
def test_exchanger_on_negative(exchanger: Exchanger):
    assert exchanger.exchange(-1) == 0
