## build
```bash
docker build . -t docker-step-4 --target prod
docker build . -t docker-step-4-dev --target dev
```

### Summary

build time after change `main.py`: ~2s
build time after change `requirements.txt`: ~45s
build dev time after change `requirements.dev.txt`: ~45s

PROD image size: 1.69GB
DEV image size: 1.72GB