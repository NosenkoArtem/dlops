import os
import typing as tp

import requests
from dependency_injector import providers
from dependency_injector.containers import DeclarativeContainer


class Storage:
    def __init__(self, config: dict):
        self._config = config
        os.makedirs(config['dir_path'], exist_ok=True)

    def save(self, content: bytes, content_id: str):
        with open(self._get_path(content_id), 'wb') as f:
            f.write(content)

    def get(self, content_id: str) -> tp.Optional[bytes]:
        content_path = self._get_path(content_id)
        if not os.path.exists(content_path):
            return None
        with open(content_path, 'rb') as f:
            return f.read()

    def _get_path(self, content_id: str):
        return os.path.join(self._config['dir_path'], content_id)


class Downloader:
    def __init__(self, storage: Storage):
        self._storage = storage

    def download(self, url: str, content_id: str):
        content = requests.get(url).content
        self._storage.save(content, content_id)


class Container(DeclarativeContainer):
    config = providers.Configuration()
    storage = providers.Factory(Storage, config.downloader)
    downloader = providers.Factory(Downloader, storage)
