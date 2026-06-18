import os.path
import shutil

import pytest

from services import Container

IMAGES_DIR = os.path.join(os.path.dirname(__file__), 'images')


@pytest.fixture
def test_image():
    with open(os.path.join(IMAGES_DIR, 'dog.jpg'), 'rb') as f:
        return f.read()


@pytest.fixture
def test_directory():
    dir_path = 'tests-dir'
    # !!! create test directory here
    yield dir_path
    # !!! remove test directory here


@pytest.fixture
def test_config(test_directory):
    return {'downloader': {'dir_path': test_directory}}


@pytest.fixture
def test_container(test_config):
    container = Container()
    container.config.from_dict(test_config)
    return container
