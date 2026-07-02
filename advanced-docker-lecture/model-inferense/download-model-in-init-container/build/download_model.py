import json
import os
import logging
from pathlib import Path
import time

import requests

FILE_SERVER_URL = os.getenv("FILE_SERVER_URL")
DATA_DIR = Path(__file__).parent / 'data'

logger = logging.getLogger(__name__)

logging.basicConfig(level=logging.INFO)


def load_model_name() -> str:
    with open("model.json", "r") as f:
        return json.load(f)["model_name"]


def download_model(model_name: str):
    target_url = f"{FILE_SERVER_URL}/{model_name}"
    logger.info("Download model from %s", target_url)
    resp = requests.get(target_url)
    target_dir = DATA_DIR / model_name
    logger.info("Save model to %s", target_dir)
    with open(target_dir, "wb") as f:
        f.write(resp.content)
    logger.info("Model ready")
    time.sleep(3)


if __name__ == "__main__":
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    download_model(load_model_name())
    logging.shutdown()
