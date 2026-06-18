from pytest_httpserver import HTTPServer

from fakes import FakeStorage
from services import Container


def test_download_end2end(test_container: Container, test_image: bytes):
    with HTTPServer() as http_server:
        pass
        # write your test here


def test_downloader_with_ovverided_storage(test_container: Container, test_image: bytes):
    with HTTPServer() as http_server:
        pass
        # write your test here
