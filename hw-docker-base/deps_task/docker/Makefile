TAG ?= deps-task
PORT ?= 1234

build:
	docker build -t $(TAG) ..

run:
	docker run --rm -p $(PORT):1234 $(TAG)