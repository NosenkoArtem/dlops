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
    os.makedirs(dir_path, exist_ok=True)
    yield dir_path
    shutil.rmtree(dir_path, ignore_errors=True)


@pytest.fixture
def test_config(test_directory):
    return {'downloader': {'dir_path': test_directory}}


@pytest.fixture
def test_container(test_config):
    container = Container()
    container.config.from_dict(test_config)
    return container
