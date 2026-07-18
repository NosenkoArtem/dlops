CHECK_IMAGE := check-image
CHECK_TAG := latest
CHECK_FULL := ${CHECK_IMAGE}:${CHECK_TAG}
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m'

build-checker-dev: build
	@docker build -f checks/Dockerfile -t ${CHECK_FULL}-dev --build-arg baseImage=${DOCKER_IMAGE}:${DOCKER_TAG}-dev .

build-checker-prod: build
	@docker build -f checks/Dockerfile -t ${CHECK_FULL} --build-arg baseImage=${DOCKER_IMAGE}:${DOCKER_TAG} .

build-checker: build-checker-prod build-checker-dev

checkers.chmod:
	@chmod +x checks/file-exists

checkers.genres:
	@./checks/file-exists weights/genres.onnx && echo ${GREEN}SUCCESS${NC} || (echo ${RED}FAIL${NC} && exit 1)

checkers.rotate:
	@./checks/file-exists weights/rotate.onnx && echo ${GREEN}SUCCESS${NC} || (echo ${RED}FAIL${NC} && exit 1)

checkers.test-not-exists-in-prod:
	@./checks/file-exists tests && echo ${RED}FAIL${NC} && exit 1 || echo ${GREEN}SUCCESS${NC}

checkers.makefile-exists:
	@./checks/file-exists Makefile && echo ${GREEN}SUCCESS${NC} || (echo ${RED}FAIL${NC} && exit 1)

checkers.requirements-dev:
	@echo ${YELLOW}"Check dev dependencies in dev image"${NC}
	@echo -n "pytest exists	" && (pip list 2> /dev/null | grep -F pytest > /dev/null) && echo ${GREEN}SUCCESS${NC} || (echo ${RED}FAIL${NC} && exit 1)
	@echo -n "pytest-cov exists	" && (pip list 2> /dev/null | grep -F pytest-cov > /dev/null) && echo ${GREEN}SUCCESS${NC} || (echo ${RED}FAIL${NC} && exit 1)
	@echo -n "wemake-python-styleguide exists	" && (pip list 2> /dev/null | grep -F wemake-python-styleguide > /dev/null) && echo ${GREEN}SUCCESS${NC} || (echo ${RED}FAIL${NC} && exit 1)

checkers.requirements-prod:
	@echo ${YELLOW}"Check dev dependencies in prod image"${NC}
	@echo -n "pytest doesn't exists	" && (pip list 2> /dev/null | grep -F pytest > /dev/null) && echo ${RED}FAIL${NC} && exit 1 || echo ${GREEN}SUCCESS${NC}
	@echo -n "pytest-cov doesn't exists	" && (pip list 2> /dev/null | grep -F pytest-cov > /dev/null) && echo ${RED}FAIL${NC} && exit 1 || echo ${GREEN}SUCCESS${NC}
	@echo -n "wemake-python-styleguide doesn't exists	" && (pip list 2> /dev/null | grep -F wemake-python-styleguide > /dev/null) && echo ${RED}FAIL${NC} && exit 1 || echo ${GREEN}SUCCESS${NC}

checkers.models: checkers.genres checkers.rotate
	@echo ${GREEN}"All model files exists"${NC}

check-base-checkers: checkers.chmod

check-dockerfile-dev:  check-base-checkers checkers.models checkers.makefile-exists checkers.requirements-dev
	@echo ${GREEN}"Dev docker image is correct"${NC}

check-dockerfile-prod: check-base-checkers checkers.models checkers.test-not-exists-in-prod checkers.requirements-prod
	@echo ${GREEN}"Prod docker image is correct"${NC}

docker.check-prod: 
	@echo ${YELLOW}"Start checking prod image"${NC}
	@docker run -it --rm ${CHECK_FULL} make -f checks/Makefile check-dockerfile-prod 

docker.check-dev:
	@echo ${YELLOW}"Start checking dev image"${NC}
	@docker run -it --rm ${CHECK_FULL}-dev make -f checks/Makefile check-dockerfile-dev

docker.check: build-checker docker.check-prod docker.check-dev

local.checks.chmod:
	@chmod +x checks/http-checker

local.checks.app_health: local.checks.chmod
	@./checks/http-checker http://localhost:8080/poster/health_check && echo ${GREEN}SUCCESS${NC} || echo ${RED}FAIL${NC}

local.checks.get.poster.genres: local.checks.chmod
	@./checks/http-checker http://localhost:8080/poster/genres && echo ${GREEN}SUCCESS${NC} || echo ${RED}FAIL${NC}


local.checks: local.checks.app_health local.checks.get.poster.genres
