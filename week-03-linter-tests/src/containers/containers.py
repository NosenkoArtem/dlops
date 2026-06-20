from dependency_injector import containers, providers

from src.config import RotateClassifierConfig, PosterClassifierConfig
from src.services.poster_analysys import PosterAnalytics
from src.services.poster_classifier import PosterClassifier
from src.services.rotate_classifier import RotateClassifier


class AppContainer(containers.DeclarativeContainer):
    config = providers.Configuration()

    poster_classifier = providers.Singleton(
        PosterClassifier,
        config=config.poster_classifier.as_(lambda cfg: PosterClassifierConfig(**cfg)),
    )

    rotate_classifier = providers.Singleton(
        RotateClassifier,
        config=config.rotate_classifier.as_(lambda cfg: RotateClassifierConfig(**cfg)),
    )

    poster_analytics = providers.Singleton(
        PosterAnalytics,
        rotate_classifier=rotate_classifier,
        poster_classifier=poster_classifier,
    )
