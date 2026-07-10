.PHONY: *

APP_PORT := 5004
IMAGE_NAME := poster-service
TAG := latest
PORT := 1234

run_app:
	python -m uvicorn app:create_app --host='0.0.0.0' --port=$(APP_PORT)

install:
	pip install -r requirements.txt

download_weights:
	wget -O weights/genres.onnx "https://www.dropbox.com/scl/fi/q6of60wo5mvi7gj1ex7ds/genres.onnx?rlkey=4yerb41kijm4c99a7qlpq8n81&st=54bia5ww&raw=1"
	wget -O weights/rotate.onnx "https://www.dropbox.com/scl/fi/mes5r8t1ya09huj6hczsf/rotate.onnx?rlkey=45l3x9oigqwluxijwxnu163zs&st=t8w81vsl&raw=1"

# скачать веса и собрать образ
build: download_weights
	docker build -t $(IMAGE_NAME):$(TAG) .

# запуск контейнера: make run TAG=<тег> PORT=<порт>
run:
	docker run --rm -p $(PORT):$(APP_PORT) $(IMAGE_NAME):$(TAG)

run_unit_tests:
	PYTHONPATH=. pytest tests/unit/

run_integration_tests:
	PYTHONPATH=. pytest tests/integration/

run_all_tests:
	make run_unit_tests
	make run_integration_tests

generate_coverage_report:
	PYTHONPATH=. pytest --cov=src --cov-report html  tests/

lint:
	flake8 src/

