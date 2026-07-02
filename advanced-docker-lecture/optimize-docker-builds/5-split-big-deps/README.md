## build
```bash
docker build . -t docker-step-5 --target prod
docker build . -t docker-step-5-dev --target dev
```

### Summary

build time after change `main.py`: ~2s
build dev time after change `main.py`: ~22s
build time after change `requirements.core.txt`: ~82s
build time after change `requirements.txt`: ~22s
build dev time after change `requirements.dev.txt`: ~22s

PROD image size: 1.69GB
DEV image size: 1.72GB