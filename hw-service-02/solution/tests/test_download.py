from pytest_httpserver import HTTPServer

from services import Container
from fakes import FakeStorage


def test_download_end2end(test_container: Container, test_image: bytes):
    with HTTPServer() as http_server:
        http_server.expect_request('/test_image.jpg').respond_with_data(response_data=test_image)
        url = http_server.url_for('/test_image.jpg')
        downloader, storage = test_container.downloader(), test_container.storage()
        downloader.download(url, 'test-content-id')

        assert storage.get('test-content-id') is not None


def test_downloader_with_ovverided_storage(test_container: Container, test_image: bytes):
    with HTTPServer() as http_server:
        http_server.expect_request('/test_image.jpg').respond_with_data(response_data=test_image)
        url = http_server.url_for('/test_image.jpg')

        with test_container.storage.override(FakeStorage({})):
            downloader, storage = test_container.downloader(), test_container.storage()

        downloader.download(url, 'test-content-id')
        assert storage.get('test-content-id') is not None
