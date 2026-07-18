.PHONY: build
build:
	docker build -t test-iamge .

.PHONY: dc.up
dc.up:
	docker compose up -d

.PHONY: dc.down
dc.down:
	docker compose down

.PHONY: run
run: dc.up
	python main.py

lint:
	flake8 main.py