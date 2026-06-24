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
        content_path = self.get_path(content_id)
        if not content_path:
            return None
        with open(content_path, 'rb') as f:
            return f.read()

    def get_path(self, content_id: str) -> tp.Optional[str]:
        content_path = self._get_path(content_id)
        if not os.path.exists(content_path):
            return None
        return content_path

    def list_ids(self) -> tp.List[str]:
        """
        (для 2-й части задания)
        возвращает список всех content_id, которые мы скачали
        """
        dir_path = self._config['dir_path']
        if not os.path.isdir(dir_path):
            return []
        return [
            name for name in os.listdir(dir_path)
            if os.path.isfile(self._get_path(name))
        ]

    def _get_path(self, content_id: str):
        return os.path.join(self._config['dir_path'], content_id)


class Downloader:
    def __init__(self, storage: Storage):
        self._storage = storage

    def download(self, url: str, content_id: str):
        content = requests.get(url).content
        self._storage.save(content, content_id)


class Statistics:
    def __init__(self, storage: Storage):
        self._storage = storage

    def get_statistics(self) -> dict:
        """
        (для 2-й части задания)
        возвращает статистику по контенту, который у нас сохранился в виде:
        {
            "n_files": 5,
            "total_size_mb": 15.434
        }
        вам может понадобиться функция os.path.getsize и методы list_ids и get_path у Storage
        """

        # your code here
        ids = self._storage.list_ids()
        total_size = 0
        for content_id in ids:
            path = self._storage.get_path(content_id)
            if path:
                total_size += os.path.getsize(path)

        return {
            'n_files': len(ids),
            'total_size_mb': round(total_size / 1024 / 1024, 3),
        }

        return res


class Container(DeclarativeContainer):
    """your-code-here"""
    config = providers.Configuration()
    storage = providers.Singleton(Storage, config=config.storage) # используем singleton, чтобы при каждом обращении к контейнеру возвращался один и тот же объект Storage
    downloader = providers.Factory(Downloader, storage=storage)
    statistics = providers.Factory(Statistics, storage=storage)


def task1():
    """
    1. Инициализация контейнера
    2. Получение объекта downloader класса Downloader из контейнера
    3. Скачать картинку при помощи downloader
    """
    config = {
        'storage': {
            'dir_path': 'test_dir',
        },
    }

    container = Container()
    container.config.from_dict(config)

    downloader = container.downloader()

    downloader.download(
        'https://hips.hearstapps.com/hmg-prod/images/cute-cat-photos-1593441022.jpg',
        'image.jpg',
    )


def task2():
    """
    1. Инициализация контейнера
    2. Перегрузить конфиг контейнера так, чтобы в перегруженном конфиге поменялся 'dir_path'
      (with container.config.override(...))
    3. Из перегруженного контейнейнера получить объект downloader и сохранить им картинку
    """

    config = {
        'storage': {
            'dir_path': 'test_dir',
        },
    }

    container = Container()
    container.config.from_dict(config)

    with container.config.override({'storage': {'dir_path': 'new_dir'}}):  # (нужно подменить test_dir на какое-то другое значение)
        downloader = container.downloader()
        downloader.download(
            'https://hips.hearstapps.com/hmg-prod/images/cute-cat-photos-1593441022.jpg',
            'image.jpg',
        )


if __name__ == '__main__':
    config = {
        'storage': {
            'dir_path': 'test_dir',
        },
    }
    storage = Storage(config['storage'])
    downloader = Downloader(storage)
    downloader.download('https://hips.hearstapps.com/hmg-prod/images/cute-cat-photos-1593441022.jpg', 'image.jpg')

    task1()
    task2()
