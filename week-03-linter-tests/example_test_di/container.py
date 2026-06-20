from dependency_injector import containers, providers

from database import Database
from service import ModelService
from service import Service


class AppContainer(containers.DeclarativeContainer):
    config = providers.Configuration()

    model = providers.Singleton(
        ModelService,
        config=config.model,
    )

    database = providers.Singleton(
        Database,
        config=config.database,
    )

    service = providers.Singleton(
        Service,
        database=database,
        model=model,
    )
