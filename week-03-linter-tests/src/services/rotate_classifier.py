import numpy as np
import onnxruntime
from numpy import typing as npt

from src.app_types import ImageNp
from src.config import RotateClassifierConfig
from src.services.preprocess_utils import preprocess

NOT_ROTATE_CODE = 3


class RotateClassifier:

    def __init__(self, config: RotateClassifierConfig):
        self._config = config
        self._ort_session = onnxruntime.InferenceSession(
            config.model_path,
            providers=config.providers,
        )

    def predict(self, image: ImageNp) -> int:
        print('rotating image')
        """Предсказание как нужно повернуть изображение.

        :param image: RGB изображение;
        :return: коды для поворотов: 0-2 - код для функции cv2.rotate, 3 - поворот не нужен.
        """

        return self._postprocess(self._predict(image))

    def _predict(self, image: ImageNp) -> npt.NDArray[np.float32]:
        ort_inputs = {
            self._ort_session.get_inputs()[0].name: preprocess(image, self._config.size),
        }
        return self._ort_session.run(None, ort_inputs)[0][0]

    def _postprocess(self, predict: npt.NDArray[np.float32]) -> int:
        return self._config.rotate_codes[predict.argmax()]
