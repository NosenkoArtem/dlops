# Докеризируем приложение (30б)

## Dockerfile
- [ ] Подготовить репозиторий для контейнеризации. 
<details>
<summary>Hint</summary>

Вспоминаем лекцию и смотрим на файл [requirements.txt](requirements.txt). Что помешает нам сделать хороший Docker контейнер?

</details>
</details>

- [ ] Создаем Dockerfile с использованием multistage. 
Хотим увидеть два стейджа: prod и dev. (Проверяется в Makefile)
- [ ] Добавляем «засовывание» моделей в образ на этапе сборки 
<details>
<summary>Hint</summary>
Для вашего удобства можете исопльзовать отдельный stage, используя минимальный образ системы -[alpine](https://hub.docker.com/_/alpine)

<details> 
<summary>Solution</summary>

```Dockerfile
FROM alpine as weight_downloader
WORKDIR /app
RUN apk --no-cache update \
    && apk --no-cache add wget make
COPY ./Makefile /app
RUN mkdir /app/weights && make download_weights
```

</details>
</details>

Для проверки выполняем команду
```bash
make hw.docker-check
```

## docker-compose 
- [ ] Создаем файл docker-compose.yaml
- [ ] Пробрасываем порт 8080 для нашего приложения
- [ ] Проверяем, что все работает по адресу http://localhost:8080/docs (если вы на макбуке, открывайте не в safari)

Для проверки выполняем команду
```bash
make hw.docker-check
```

Проверяем результат своей работы 
```bash
make hw.check
```

### Advanced уровень за доп. баллы (можно получить до 15 доп. баллов)
За доп балы можете попробовать реализовать 
- [ ] добавить healthcheks для контейнера с приложеним
- [ ] добавления модели на этапе деплоя. Т.е в одном контейнере качаем модель в вольюм, а в контейнере app делаем mount. На этом этапе упадут тесты с помощью Make - так и задумано =).


### Настройка окружения (python3.10+)

Сначала создать и активировать venv:

```bash
python3 -m venv venv
. venv/bin/activate
```

Дальше поставить зависимости:

```bash
make install
```
### Команды

#### Подготовка
* `make install` - установка библиотек
* `make download_weights` - скачать веса моделек

#### Запуск сервиса
* `make run_app` - запустить сервис. Можно с аргументом `APP_PORT`

#### Сборка образа
* `make build` - собрать образ. Можно с аргументами `DOCKER_TAG`, `DOCKER_IMAGE`

#### Статический анализ
* `make lint` - запуск линтеров

#### Тестирование
* `make run_unit_tests` - запуск юнит-тестов
* `make run_integration_tests` - запуск интеграционных тестов
* `make run_all_tests` - запуск всех тестов
* `make generate_coverage_report` - сгенерировать coverage-отчет

