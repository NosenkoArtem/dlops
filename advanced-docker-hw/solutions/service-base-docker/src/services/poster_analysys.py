import cv2

from src.app_types import ImageNp
from src.services.poster_classifier import PosterClassifier
from src.services.rotate_classifier import RotateClassifier, NOT_ROTATE_CODE


class PosterAnalytics:

    def __init__(self, rotate_classifier: RotateClassifier, poster_classifier: PosterClassifier):
        self._rotate_classifier = rotate_classifier
        self._poster_classifier = poster_classifier

    @property
    def genres(self):
        return self._poster_classifier.classes

    def predict(self, image: ImageNp) -> list[str]:
        rotate_code = self._rotate_classifier.predict(image)
        if rotate_code != NOT_ROTATE_CODE:
            image = cv2.rotate(image, rotate_code)
        return self._poster_classifier.predict(image)

    def predict_proba(self, image: ImageNp) -> dict[str, float]:
        rotate_code = self._rotate_classifier.predict(image)
        if rotate_code != NOT_ROTATE_CODE:
            image = cv2.rotate(image, rotate_code)
        return self._poster_classifier.predict_proba(image)
