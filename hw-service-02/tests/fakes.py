class FakeStorage:
    def __init__(self, config: dict):
        self._content_id2content = {}
        self._config = config

    def get(self, content_id: str):
        return self._content_id2content.get(content_id)

    def save(self, content: bytes, content_id: str):
        self._content_id2content[content_id] = content
