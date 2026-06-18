class FakeStorage:
    def __init__(self, config: dict):
        self._content_id2content = {}

    def get(self, content_id: str):
        raise NotImplementedError('Implement me!')

    def save(self, content: bytes, content_id: str):
        raise NotImplementedError('Implement me!')
