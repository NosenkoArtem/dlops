class Database:
    def __init__(self, config: dict):
        self.folder = config.get('folder')

    def save(self, data: str, result: bool, filename: str):
        # save to prod db
        with open(f'./{self.folder}/{filename}', 'w') as f:
            f.write(f'{data} - {result}')

    def load(self, filename: str):
        # load from prod db
        with open(f'./{self.folder}/{filename}', 'r') as f:
            f.read()
