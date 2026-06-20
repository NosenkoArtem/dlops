import random
from datetime import datetime

from database import Database


class ModelService:

    def __init__(self, config: dict):
        pass

    def predict(self, data):
        print('real predict')
        return random.random()


class Service:

    def __init__(self, model: ModelService, database: Database):
        self._model = model
        self._db = database

    def process_result(self, data: str) -> bool:
        result = False
        model_result = self._model.predict(data)
        if model_result > 0.5:
            result = True
        self._db.save(data, result, f'data_{str(datetime.now())}')
        return result
