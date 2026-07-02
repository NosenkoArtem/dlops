from dependency_injector import containers, providers

from database import Database
from service import ModelService
from service import Service


class AppContainer(containers.DeclarativeContainer):
    config = providers.Configuration()

    model = providers.Factory(
        ModelService,
        config=config.model,
    )

    database = providers.Factory(
        Database,
        config=config.database,
    )

    service = providers.Factory(
        Service,
        database=database,
        model=model,
    )
