from pytest_httpserver import HTTPServer

from fakes import FakeStorage
from services import Container


def test_download_end2end(test_container: Container, test_image: bytes):
    with HTTPServer() as http_server:
        http_server.expect_request('/test_image.jpg').respond_with_data(
            response_data=test_image,
        )
        image_url = http_server.url_for('/test_image.jpg')

        downloader = test_container.downloader()
        storage = test_container.storage()
        downloader.download(image_url, 'test-content-id')

        assert storage.get('test-content-id') == test_image


def test_downloader_with_ovverided_storage(test_container: Container, test_image: bytes):
    with HTTPServer() as http_server:
        http_server.expect_request('/test_image.jpg').respond_with_data(
            response_data=test_image,
        )
        image_url = http_server.url_for('/test_image.jpg')

        fake_storage = FakeStorage({})
        test_container.storage.override(fake_storage)

        downloader = test_container.downloader()
        downloader.download(image_url, 'test-content-id')

        assert fake_storage.get('test-content-id') == test_image
