from pydantic import BaseSettings


class PosterClassifierConfig(BaseSettings):
    model_path: str
    providers: list[str]
    threshold: float
    size: tuple[int, int]
    classes: dict[str, int]


class RotateClassifierConfig(BaseSettings):
    model_path: str
    providers: list[str]
    size: tuple[int, int]
    rotate_codes: tuple[int, int, int, int]


class AppConfig(BaseSettings):
    poster_classifier: PosterClassifierConfig
    rotate_classifier: RotateClassifierConfig
