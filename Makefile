.PHONY: install lint test build run clean

install:
	pip3 install -r requirements.txt

lint:
	python3 -m flake8 src/ tests/

test:
	python3 -m pytest tests/ -v --cov=src --cov-report=html

build:
	docker build -t myapp:latest .

run:
	docker-compose up --build

clean:
	rm -rf htmlcov/ .pytest_cache/ __pycache__/
	docker-compose down --rmi local
