import pytest
from typing_extensions import override


class FakeModel:

    def predict(self, data):
        print('fake predict')
        return 0.5

class FakeDB:
    def save(self, data, result, filename):
        pass


def test_service_not_fail(app_container):
    with app_container.reset_singletons():
        with app_container.model.override(FakeModel()), \
                app_container.database.override(FakeDB()):
            service = app_container.service()
            service.process_result('test_data')

def test_service_full_integration(app_container):
    service = app_container.service()
    service.process_result('my_data')
