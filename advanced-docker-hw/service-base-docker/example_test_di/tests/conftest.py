import os

import pytest
from omegaconf import OmegaConf

from container import AppContainer

TESTS_DIR = 'tests'

@pytest.fixture(scope='session')
def app_config():
    return OmegaConf.load(os.path.join(TESTS_DIR, 'test_config.yaml'))


@pytest.fixture(scope='function')
def app_container(app_config):
    container = AppContainer()
    container.config.from_dict(app_config)
    return container

