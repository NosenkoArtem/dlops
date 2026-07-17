.PHONY: install run up down help

PYTHON ?= python
PIP ?= $(PYTHON) -m pip

install:
	$(PIP) install -r requirements.txt

up:
	docker compose up -d

down:
	docker compose down

run:
	$(PYTHON) -c "import os, subprocess, sys; os.environ['QDRANT_URL']='http://localhost:6333'; subprocess.check_call([sys.executable, 'main.py'])"

help:
	@echo "Available targets:"
	@echo "  make install   Install Python dependencies"
	@echo "  make up        Start Qdrant via docker compose"
	@echo "  make down      Stop Qdrant"
	@echo "  make run       Run the main.py sample application"
