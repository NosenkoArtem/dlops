import pytest
from time import sleep

from examples import Exchanger

@pytest.fixture(scope='session')
def default_rate():
    return 10

@pytest.fixture
def exchanger(default_rate):
    return Exchanger(rate=default_rate)
