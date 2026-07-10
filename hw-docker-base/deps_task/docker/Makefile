.PHONY: build run

IMAGE_NAME := deps-task
TAG := latest
PORT := 1234

# Контекст сборки родительская папка deps_task
build:
	docker build -t $(IMAGE_NAME):$(TAG) ..

# Внутри контейнера порт 1234, пробрасываем наружу
run:
	docker run --rm -p $(PORT):1234 $(IMAGE_NAME):$(TAG)
