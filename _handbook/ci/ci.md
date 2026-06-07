---
jupytext:
  text_representation:
    extension: .md
    format_name: myst
kernelspec:
  display_name: Python 3
  language: python
  name: python3
---

# CI/CD, Gitlab CI

## Снова начинаем с простого примера

Вы выкатили первую версию своей поделки на пользователей. Дальше есть два варианта:
* Работает - не трожь
* Будем ее развивать

Если вас устраивает первый вариант и через пару месяцев вас не сожрали конкуренты - поздравляю, 
вы прекрасны. Но обычно свои поделки приходится развивать и поддерживать :)

Обычно в команде вы не один. И вот через пару месяцев работы вы решили катнуть новую версию.
Выкатываете свое приложение. И... Вжух и ничего не работает. Вы в панике приступаете к поиску коммита "на котором работало", 
вспоминаете, чем процесс сборки предыдущей версии отличался от сборки текущей версии. Заливаете и
на сервак старую версию и пытаетесь ее собрать, но она не билдится... Вы забыли, что старая версия работала на питоне 3.11, а на этом серваке стоит 3.6. А самое прекрасное, что всё это время бизнес теряет деньги, а ваш саппорт разрывают 
недовольные клиенты.

Один из выходов из этой ситуации:
![](assets/harold-link.png)

Но это выход для слабых, а мы будем лечить процессы:)
::::{grid}
:::{grid-item}
**Что можно вынести из фиаско выше:** 
* Перед выкаткой на прод, нужно проверить, что приложение вообще собирается
* Неплохо, чтобы каждая версия проходила тесты:
    * Для начала юниты
    * Потом интеграционные
    * Еще бы функциональных не помешало!
    * Полирнем ещё сквозными
    * И нагрузочными
* Перед выкаткой на прод, приложение для начала нужно раскатать и потыкать в тестовой среде
* Приготовить план быстрого отката к предыдущей версии

:::
:::{grid-item}
:columns: 4
![](assets/release.png)
:::
::::
Теперь перед каждой выкаткой новой версии вы проходите ручками по чек-листу выше. 
```bash
make run_unit_tests
```

Ждем, пока пройдут юниты... Затем

```bash
make run_integration_tests
```

.. и так далее.

Теперь вы почти уверены в том, что с новой версией всё хорошо. Вы прекрасны!  

И вот вы снова работаете над новой версией пару месяцев. Настало время релиза. Вы прогоняете свой чеклист и он показывает, 
что код сломался.

Хотите понять, где что-то пошло не так. Открываете граф гита, а там...
![](assets/git-graph.png)

Вы тратите недельку-другую, чтобы починить код. Теперь, судя по тестам, всё починено. 

Но выкатывать всё равно страшно. Последний раз вы что-то релизили два месяца назад. Вы вполне могли забыть какой-то
из ритуалов проверки качества и при релизе что-то снова отвалится. Вы ещё на десять раз всё перепроверяете и только 
потом решаете доставить новую версию до клиентов.

Теперь каждый релиз для вас это что-то страшное. За два месяца вы успели забыть, как релизили в прошлый раз. Поэтому
каждый шаг проверки будете перепроверять по несколько раз. Если что-то в ходе проверки не так, то вам нужно перепроверять
весь новый код, который ваша команда успела написать за два месяца. А после всех проверок всё равно нет уверенности в том,
что приложение работает как надо и на проде ничего не отвалится... Вам страшно и некомфортно релизить.

````{admonition} Мудрость от Конфуция
:class: important
А оно обязательно когда-нибудь отвалится. В сложных приложениях невозможно предусмотреть абсолютно всё. 

Важно 
уметь быстро реагировать на косяки и быстро доставлять фиксы до клиентов
````

Как перестать бояться события «релиз»? Превратить его в непрерывный процесс!

Если релизить часто и превратить это в процесс, то:
* Уже не страшно. Я релизил пару дней назад, руки помнят!
* Отвалится - раскатим прошлый релиз и пофиксим! За пару дней немного кода написали. За часок фиксанем

То есть мы перешли от релизов-событий вида «мы работали целый год и выпустили новую версию Call of Duty» к релизному
процессу, где отдельно взятому релизу не стыдно быть релизом вида «мы перекрасили кнопку из бирюзового в аквамариновый».

И еще раз для закрепления. Благодаря этому мы:
* Не боимся релизить
* Можем быстро доставить мини-фичи или фиксы до клиентов

```{important}
Здесь уже не раз было сказано про страх релизов. *FDD (Fear Driven Development)* - это очень опасная вещь, которая может
сильно тормозить вашу команду (и компанию). Если чувствуете, что боитесь релизить - выясните причину и потюньте процессы.
Релизить должно быть легко и приятно. <strike>Даже в пятницу:)</strike>
```

Сейчас от быстрых мини-релизов нас отделяет следующая проблема: перед выкаткой приложения мы должны руками протестировать
наше приложение, собрать его и доставить до продакшн-сервера. 

В идеале хотелось, чтобы все проверки того, что приложение
работает, проводились на каждом коммите. Тогда мы можем воспринимать каждый коммит, который прошел все проверки, как
новую рабочую версию нашего приложения. Заодно при таком подходе мы можем быстро локализовать и фиксить баги. Но ручной
процесс прогона тестов и сборки ставят крест на этом подходе, т.к. это будет слишком долго и быстро задолбает всю команду.

Если программисту что-то лень повторять много раз, то...он это автоматизирует! 

Здесь нас выручат инструменты, которые позволят на каждый коммит **автоматически** проверить что:
* Тесты проходят
* Линтеры тоже
* Приложение собирается
* Приложение хорошо чувствует себя в какой-нибудь тестовой среде

И по одной кнопке в UI смогут порелизить важе приложение или откатить к прежней версии. 

Теперь при каждом «зеленом» (который прошел все проверки) коммите мы будем уверены в новом коде. 
А релизить по одной кнопке в UI - сплошное удовольствие!

Для такой автоматизации существуют разные инструменты. Наверное, самые популярные это: 
* [Gitlab CI/CD](https://docs.gitlab.com/ee/ci/)
* [Github actions](https://docs.github.com/en/actions)
* [Jenkins](https://www.jenkins.io/)
* [Travis](https://www.travis-ci.com/)
* [TeamCity](https://www.jetbrains.com/ru-ru/teamcity/)

На нашем курсе будем работать с Gitlab-CI. 

Теперь пришло время помедитировать над картинкой, которую все показывают, когда говорят про CI/CD:)

![](assets/cicd.png)

* *CI - Continuous Integration*
* *CD - Continuous Delivery* (иногда под CD могут иметь в виду *Continuous Deployment*, т.е. только Deploy из картинки выше)

**CI** - мы непрерывно (часто) льём новый код в текущую master-версию (ветку) нашего приложения. Мы так же часто следим
за тем, что все тесты зеленые и приложение собирается. 

**CD** - мы превращаем событие релиза (редкое, должно накопиться много кода) в непрерывный процесс доставки новых (мини-) 
фич/фиксов до клиентов. 

Картинку нужно понимать примерно так:

Мы написали немного кода. Текущая версия кода собралась и прошла (автоматизированные) проверки. Мы не ждём, пока
накопится ещё пару миллионов строк кода, а сразу выкатываем изменения на клиентов. После релиза мы продолжаем писать новый код.
А после того как написали и прошли проверки, сразу выкатили.. И так до бесконечности.

Мы превратили события 
* Слить свою огромную develop-ветку в мастер
* Релизнуть новую версию, в которой миллиард изменений

в непрерывный процесс сливания небольших изменений и небольших релизов. 

Теперь мы не боимся коммитить и релизить!

```{note}
Не всегда удается часто релизить новые версии на клиентов. Пусть вы работаете над большой фичей, которую на клиентов 
нужно раскатывать целиком, а по маленьким частям нельзя. Например, из-за того, что конкуренты пронюхают и сделают быстрее:)


В таком случае мы сохраним тот же процесс, просто будем раскатывать новые версии приложения в какой-нибудь тестовой среде.

```

На этом мотивационная часть всё, полетели тыкать Gitlab-CI/CD 🚀


## Gitlab CI/CD

Gitlab-CI/CD берет инструкции с тем, как вы собираетесь проверять/выкатывать ваш код. Эти инструкции gitlab передает на
сервак (runner), на котором они выполнятся.

Инструкции для CI находятся в файлике `.gitlab-ci.yml`, который нужно положить в корень репозитория. 

![](assets/ci-examples/ci-repo.png)

Пример того, как может выглядеть такой файлик:

![](assets/ci-examples/ci-example.png)

Пока не пугаемся, чуть позже всё разберем:)

По этим инструкциям gitlab прогоняет CI-пайплайн. А ещё очень клёво его визуализирует 

![](assets/ci-examples/ci-pipeline.png)


А теперь поехали писать свои первые CI-пайплайны!

В [этом репозитории](https://gitlab.deepschool.ru/a.kravchuk/ci-examples) собрали несколько примеров CI-пайплайнов, которые
будем разбирать ниже. Каждая ветка - отдельный пример. Приветствуется зайти в этот репозиторий, поперещелкивать ветки и
помедитировать на `.gitlab-ci.yml` файлики, пайплайны и выхлопы джоб (с этими новыми словами познакомимся в 
следующей карусельке). 

Дальше в примерах будет идти каруселька с кодом/скринами, а под ней небольшое описание.

```````{dropdown} Hello World в gitlab-ci
``````{card}
`````{tab-set}
````{tab-item} .gitlab-ci
```{code-block} yaml
image: ubuntu:20.04

stages:
  - hello

hello-world:
  stage: hello
  script:
    - echo "Hello world!"

```
• [ссылка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/blob/hello-world/.gitlab-ci.yml) • [ветка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples)

````

````{tab-item} pipeline
![](assets/ci-examples/01-pipeline.png)
• [ссылка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/pipelines/47) • [ветка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples)
````

````{tab-item} job
![](assets/ci-examples/01-job.png****)
• [ссылка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/jobs/151) • [ветка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples)

````
`````
**Новые слова:** 

Весь CI-пайплайн можно разбить на несколько стадий, например:
* Прогоняем тесты
* Собираем приложение
* Деплоим приложение на сервер

Каждая стадия может состоять из нескольких джоб (job).

Например, в стадии тестов могут быть такие джобы:

* Прогнать юнит-тесты
* Прогнать интеграционные тесты
* Прогнать нагрузочные тесты



Ключевым словом `stages` в .gitlab-ci файлике мы перечисляем все стадии, которые есть в нашем пайплайне.

Далее в нашем gitlab-ci  файлике идёт ключ `hello-world`. Таким образом мы завели новую джобу и дали ей название
hello-world. При помощи ключевого слова `stage` мы сообщили, к какому стейджу она относится (к hello).

```{important}
Указывать `stage` - это обязательно. И указанный стейдж должен содержаться в списке `stages`. 
```

Далее видим ключевое слово `script`. Здесь через чёрточку мы пишем список команд, которые хотим
выполнить. В примере ниже мы просто поздоровались с миром через [echo](https://losst.pro/komanda-echo-v-linux).

А, например, `script` для прогона тестов может выглядеть как-то так:
```yaml
script:
  - pip install -r requirements.txt
  - make run_unit_tests
```
Ключевое слово `image` говорит нам, в каком контейнере будет прогоняться джоба. Здесь мы взяли дефолтную ubuntu:20.04.

Если в UI пайплайна (`pipeline` в карусельке) нажать на джобу, то нас перекинет на выхлоп этой джобы (`job` в карусельке).
``````
``````{card}
`````{tab-set}
````{tab-item} .gitlab-ci
```{code-block} yaml
image: python:3.8

stages:
  - tests

run-test:
  stage: tests
  script:
    - pip3 install pytest
    - pytest tests

```
• [ссылка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/blob/tests-example/.gitlab-ci.yml) • [ветка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/tree/tests-example)

````
````{tab-item} Репо

![](assets/ci-examples/14-repo.png)

• [ссылка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/tree/tests-example) • [ветка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/tree/tests-example)

````
````{tab-item} job

![](assets/ci-examples/14-job.png)

• [ссылка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/jobs/180) • [ветка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/tree/tests-example)

````

`````

Команды в `script` выполняются из корня репозитория. В этом примере в репозитории у нас лежит папочка tests. Давайте
в `script` установим `pytest` и натравим его на эту папку.
``````
```````

```````{dropdown} Разбираемся с job'ами и stage'ами
``````{card}
`````{tab-set}
````{tab-item} .gitlab-ci
```{code-block} yaml
image: ubuntu:20.04

stages:
  - hello

hello-world-20-04:
  stage: hello
  script:
    - echo "Hello from Ubuntu $(cat /etc/lsb-release | grep DISTRIB_RELEASE | cut -f 2 -d "=")"

hello-world-18-04:
  stage: hello
  image: ubuntu:18.04
  script:
    - echo "Hello from Ubuntu $(cat /etc/lsb-release | grep DISTRIB_RELEASE | cut -f 2 -d "=")"


```
• [ссылка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/blob/hello-from-different-ubuntu/.gitlab-ci.yml) • [ветка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/tree/hello-from-different-ubuntu)
````

````{tab-item} pipeline
![](assets/ci-examples/02-pipeline.png)
• [ссылка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/pipelines/51)
````

````{tab-item} job1
![](assets/ci-examples/02-job1.png)
• [ссылка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/jobs/161) • [ветка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/tree/hello-from-different-ubuntu)
````

````{tab-item} job2
![](assets/ci-examples/02-job2.png)
• [ссылка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/jobs/160) • [ветка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/tree/hello-from-different-ubuntu)
````
`````

В этом примере посмотрим на пример пайплайна, который состоит из одного стейджа и двух джоб. Здесь нужно обратить внимание
на то, что у джобы `hello-world-18-04` мы переопределили `image`. `image`, который висит вверху файлика - глобальный. Это
значит, что все джобы по дефолту будут запускаться с ним. Но в каждой конкретной джобе его можно переопределить. И сейчас
джоба `hello-world-18-04` будет запускаться в контейнере с ubuntu 18.04, а джоба `hello-world-20-04` с дефолтным образом, 
т.е. с ubuntu:20.04.
``````
``````{card}
`````{tab-set}
````{tab-item} .gitlab-ci
```{code-block} yaml
image: ubuntu:20.04

stages:
  - hello-first
  - hello-second

hello-world-20-04:
  stage: hello-first
  script:
    - echo "Hello from Ubuntu $(cat /etc/lsb-release | grep DISTRIB_RELEASE | cut -f 2 -d "=")"

common-hello1:
  stage: hello-first
  script:
    - echo "Hello!"

hello-world-18-04:
  stage: hello-second
  image: ubuntu:18.04
  script:
    - echo "Hello from Ubuntu $(cat /etc/lsb-release | grep DISTRIB_RELEASE | cut -f 2 -d "=")"

common-hello2:
  stage: hello-second
  image: ubuntu:18.04
  script:
    - echo "Hello!"
```
• [ссылка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/blob/hello-pipeline/.gitlab-ci.yml) • [ветка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/tree/hello-pipeline)
````

````{tab-item} pipeline
![](assets/ci-examples/03-pipeline.png)
• [ссылка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/pipelines/52) • [ветка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/tree/hello-pipeline)
````

`````

Пример пайплайна, который состоит из двух стейджей. И в каждом стейдже по две джобы.
``````
``````{card}
`````{tab-set}
````{tab-item} .gitlab-ci
```{code-block} yaml
image: ubuntu:20.04

stages:
  - hello-first
  - hello-second

hello-world-20-04:
  stage: hello-first
  script:
    - echo "Hello from Ubuntu $(cat /etc/lsb-release | grep DISTRIB_RELEASE | cut -f 2 -d "=")"

fail:
  stage: hello-first
  script:
    - echo "i'm going to crash!"
    - exit 1  # выход с кодом != 0 значит что мы где-то сфейлились 

hello-world-18-04:
  stage: hello-second
  image: ubuntu:18.04
  script:
    - echo "Hello from Ubuntu $(cat /etc/lsb-release | grep DISTRIB_RELEASE | cut -f 2 -d "=")"

common-hello2:
  stage: hello-second
  image: ubuntu:18.04
  script:
    - echo "Hello!"

```
• [ссылка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/blob/hello-failed-pipeline/.gitlab-ci.yml) • [ветка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/tree/hello-failed-pipeline)
````

````{tab-item} pipeline
![](assets/ci-examples/04-pipeline.png)
• [ссылка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/pipelines/50) • [ветка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/tree/hello-failed-pipeline)
````

````{tab-item} fail job
![](assets/ci-examples/04-job.png)
• [ссылка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/jobs/157) • [ветка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/tree/hello-failed-pipeline)
````
````{tab-item} Репо
![](assets/ci-examples/04-repo.png)
• [ссылка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/tree/hello-failed-pipeline)
````
`````

Если одна из джоб в стейдже падает (например, упали тесты), то считается, что пайплайн не прошел. В таком случае джобы из
следующих стейджей даже не будут запускаться.
``````
``````{card}
`````{tab-set}
````{tab-item} .gitlab-ci
```{code-block} yaml
image: ubuntu:20.04

stages:
  - deploy

deploy_staging:
  stage: deploy
  script:
    - echo "Run in staging"

deploy_prod:
  stage: deploy
  needs:
    - deploy_staging
  script:
    - echo "Run in production"


```
• [ссылка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/blob/needs-example/.gitlab-ci.yml) • [ветка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/tree/needs-example)
````

````{tab-item} pipeline Stage

![](assets/ci-examples/09-pipeline-1.png)

• [ссылка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/pipelines/61) • [ветка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/tree/needs-example)
````

````{tab-item} pipeline Job deps

![](assets/ci-examples/09-pipeline-2.png)

• [ссылка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/pipelines/61) • [ветка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/tree/needs-example)
````
`````


До этого мы запускали джобы независимо. Это означало, что они могли запуститься в произвольном порядке или параллельно.
Но бывает так, что одна джоба должна **обязательно** запускаться только в случае, если успешно прошла другая. Например, 
деплоить на продакшн стоит только после того, как мы все проверили на стейджинге. 

Ключевое слово `needs` говорит, что данная джоба будет
запущена только после того, как завершатся перечисленные через `-` джобы.
``````
``````{card}
`````{tab-set}
````{tab-item} .gitlab-ci
```{code-block} yaml
image: ubuntu:20.04

stages:
  - build
  - deploy

build:
  stage: build
  script:
    - echo "Run build"

deploy_staging:
  stage: deploy
  when: manual
  needs:
    - build
  script:
    - echo "Run in staging"

deploy_prod:
  stage: deploy
  when: manual
  needs:
    - deploy_staging
  script:
    - echo "Run in production"
```
• [ссылка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/blob/needs-manual-example/.gitlab-ci.yml) • [ветка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/tree/needs-manual-example)
````

````{tab-item} pipeline Job deps (до нажатия кнопки)

![](assets/ci-examples/10-pipeline-1.png)

• [ссылка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/pipelines/60) • [ветка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/tree/needs-manual-example)
````

````{tab-item} pipeline Job deps (после нажатия кнопки)

![](assets/ci-examples/10-pipeline-2.png)

• [ссылка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/pipelines/60) • [ветка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/tree/needs-manual-example)
````
`````

Иногда хочется, чтобы какие-то действия совершались "ручным аппрувом". Т.е. например, мы не хотим деплоить наше приложение при
каждом коммите. А хотим, чтобы когда настало время, разработчик из нашей команды нажал кнопку "ДЕПЛОЙ".

С таким желанием нам поможет `when: manual`. Такая джоба будет запущена только когда (when)  кто-то руками
 (manual) нажмет на кнопку с ее запуском.
``````
``````{card}
`````{tab-set}
````{tab-item} .gitlab-ci
```{code-block} yaml
image: ubuntu:20.04

stages:
  - qa
  - build
  - deploy

lint:
  stage: qa
  allow_failure: true
  script:
    - echo "i'm going to crash!"
    - exit 1

unit_tests:
  stage: qa
  script:
    - echo "run units"

func_tests:
  stage: qa
  except:
    - jobs-big-example
  script:
    - echo "run func tests"

load_tests:
  stage: qa
  only:
    - master
  script:
    - echo "run load tests"

build:
  stage: build
  script:
    - echo "Run build"

deploy_staging:
  stage: deploy
  when: manual
  needs:
    - build
  script:
    - echo "Run in staging"

deploy_prod:
  stage: deploy
  when: manual
  needs:
    - deploy_staging
  script:
    - echo "Run in production"
```
• [ссылка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/blob/jobs-big-example/.gitlab-ci.yml) • [ветка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/tree/jobs-big-example)
````



````{tab-item} pipeline

![](assets/ci-examples/11-pipeline.png)

• [ссылка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/pipelines/62) • [ветка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/tree/jobs-big-example)
````
`````
Иногда может быть так, что ничего страшного в том, что какая-то джоба упадет. Чтобы от падения какой-то джобы не падал
весь пайплайн, нужно добавить `allow_failure: true` в ее описании. Но мы очень не советуем злоупотреблять этим трюком!
``````
```````


```````{dropdown} Разбираемся с переменнымы
``````{card}
`````{tab-set}
````{tab-item} .gitlab-ci
```{code-block} yaml
image: ubuntu:20.04

stages:
  - variable-example

variables:
  FIRST_NAME: "Dear"
  LAST_NAME: "Student"

hello:
  stage: variable-example
  script:
    - echo "Hello ${FIRST_NAME} ${LAST_NAME}!"

hello-override:
  stage: variable-example
  variables:
    FIRST_NAME: "Wow"  # Переопределили  переменную FIRST_NAME для этой джобы
    THIRD_NAME: "omg"  # Завели переменную, которой не было в глобальных variables
  script:
    - echo "Hello ${FIRST_NAME} ${LAST_NAME} ${THIRD_NAME}!"

```
• [ссылка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/blob/hello-with-variable/.gitlab-ci.yml) • [ветка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/tree/hello-with-variable)
````

````{tab-item} hello job
![](assets/ci-examples/05-job1.png)
• [ссылка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/jobs/166) • [ветка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/tree/hello-with-variable)
````

````{tab-item} hello-override job
![](assets/ci-examples/05-job2.png)
• [ссылка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/jobs/167) • [ветка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/tree/hello-with-variable)
````


`````
Для того чтобы передать переменные окружения в контейнер каждому из стейджей, используется ключевое слово `variables`. 
Внутри каждой джобы можно переопределить (или задать новые) переменные. В примере выше в джобе `hello-override` мы переопределили переменную
`FIRST_NAME`. Переменную `LAST_NAME` мы не трогали и она возьмется из объявленных глобально. Так же мы определили новую
переменную `THIRD_NAME`.
``````
``````{card}
`````{tab-set}
````{tab-item} .gitlab-ci
```{code-block} yaml
image: ubuntu:20.04

stages:
  - echo-vars

hello:
  stage: echo-vars
  script:
    - echo "My job is ${CI_JOB_NAME}, my branch is  ${CI_COMMIT_BRANCH}!"

```
• [ссылка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/blob/variables-gitlab-ci/.gitlab-ci.yml) • [ветка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/tree/variables-gitlab-ci)
````

````{tab-item} hello job
![](assets/ci-examples/06-job.png)

• [ссылка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/jobs/170) • [ветка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/tree/variables-gitlab-ci)
````

`````

У гитлаба есть [мульён](https://docs.gitlab.com/ee/ci/variables/predefined_variables.html) своих переменных, которые доступны
в пайплайне. Например, там есть хеш коммита, на котором сейчас гоняется пайплайн, название ветки, название джобы и т.д.
``````
``````{card}
`````{tab-set}
````{tab-item} .gitlab-ci
```{code-block} yaml
image: ubuntu:20.04

stages:
  - hello

hello_from_variable:
  stage: hello
  script:
    - echo "${VARIABLE_ARG}"

hello_from_file:
  stage: hello
  script:
    - echo $(cat ${FILE_ARG})

```
• [ссылка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/blob/variables-repo/.gitlab-ci.yml) • [ветка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/tree/variables-repo)
````

````{tab-item} variables
![](assets/ci-examples/07-variables.png)

• [ссылка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/settings/ci_cd) • [ветка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/tree/variables-repo)
````

````{tab-item} VARIABLE_ARG
![](assets/ci-examples/07-var.png)

• [ссылка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/settings/ci_cd) • [ветка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/tree/variables-repo)
````

````{tab-item} FILE_ARG
![](assets/ci-examples/07-file.png)

• [ссылка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/settings/ci_cd) • [ветка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/tree/variables-repo)
````

````{tab-item} hello_from_variable job
![](assets/ci-examples/07-job-var.png)

• [ссылка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/jobs/201) • [ветка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/tree/variables-repo)
````

````{tab-item} hello_from_file job
![](assets/ci-examples/07-job-file.png)

• [ссылка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/jobs/202) • [ветка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/tree/variables-repo)
````

`````

Не всегда светить переменными окружения в коде это хорошая идея. Например, лучше не оставлять в коде пароли/ключи/токены.
Также не всегда хочется мучиться с хранилищами секретов типа [Vault](https://habr.com/ru/post/306812/). 

Сейчас нам помогут [переменные проекта](https://docs.gitlab.com/ee/ci/variables/#add-a-cicd-variable-to-a-project). 
В репозитории нужно проделать путь: **Settings -> CI/CD -> Variables**.

В карусельке можно посмотреть, как их настраивать. После определения переменные станут доступны в нашем пайплайне.

В Gitlab'е переменные могут быть двух типов: 
* **Variable**: самая обычная переменная окружения
* **File**: можно воспринимать как файл, в который мы записали какое-то значение. Этот файл будет доступен по пути, который
равен названию заданной переменной.
``````

``````{card}
`````{tab-set}
````{tab-item} .gitlab-ci
```{code-block} yaml
image: ubuntu:20.04

stages:
  - deploy

deploy_staging:
  stage: deploy
  environment:   
    name: staging   # Запускаем в staging-окружении
  script:
    - echo "Run with secret key ${SECRET_KEY}"

deploy_prod:
  stage: deploy
  environment:
    name: production  # Запускаем в production-окружении
  script:
    - echo "Run with secret key ${SECRET_KEY}"


```
• [ссылка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/blob/variables-env/.gitlab-ci.yml) • [ветка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/tree/variables-env)
````

````{tab-item} variables
![](assets/ci-examples/08-variables.png)

• [ссылка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/settings/ci_cd) • [ветка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/tree/variables-env)
````

````{tab-item} SECRET_KEY staging
![](assets/ci-examples/08-var-staging.png)

• [ссылка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/settings/ci_cd) • [ветка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/tree/variables-env)
````

````{tab-item} SECRET_KEY production
![](assets/ci-examples/08-var-prod.png)

• [ссылка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/settings/ci_cd) • [ветка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/tree/variables-env)
````

````{tab-item} deploy_staging job
![](assets/ci-examples/08-job-staging.png)

• [ссылка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/jobs/203) • [ветка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/tree/variables-env)
````

````{tab-item} deploy_prod job
![](assets/ci-examples/08-job-prod.png)

• [ссылка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/jobs/204) • [ветка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/tree/variables-env)
````
`````

Для некоторых переменных хочется, чтобы они имели разное значение в зависимости от окружения. Например, на стейджинге мы
хотим ходить в одну базу, а на проде в другую. С этим нам поможет ключевое слово `environment`.
``````
```````

```````{dropdown} Anchors, Include, triggers

``````{card}
`````{tab-set}
````{tab-item} Было
```{code-block} yaml
image: ubuntu:20.04

stages:
  - example

first:
  stage: example
  script:
    - echo "Run first job"
  before_script:
    - echo "Setup!"
    - echo "Before!"
    - echo "Job!"
second:
  stage: example
  script:
    - echo "Run second job"
  before_script:
    - echo "Setup!"
    - echo "Before!"
    - echo "Job!"
```
• [ссылка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/blob/anchors/.gitlab-ci-before.yml) • [ветка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/tree/anchors?ref_type=heads)
````
````{tab-item} Стало
```{code-block} yaml
image: ubuntu:20.04

stages:
  - example

.prepare-template: &prepare-template
  before_script:
    - echo "Setup!"
    - echo "Before!"
    - echo "Job!"

first:
  stage: example
  script:
    - echo "Run first job"
  <<: *prepare-template

second:
  stage: example
  script:
    - echo "Run second job"
  <<: *prepare-template
```
• [ссылка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/blob/anchors/.gitlab-ci.yml) • [ветка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/tree/anchors?ref_type=heads)
````
`````
[Дока](https://docs.gitlab.com/ee/ci/yaml/yaml_optimization.html).

Бывает так, что в CI-пайплайне у разных джоб вам нужно выполнить буквально одинаковые действия. Например, перед стартом
джобы вам нужно сделать какую-то подготовку. И эта подготовка может быть одинаковой для нескольких джоб пайплайна.

В примере "Было" у джоб first и second одинаковый `before_script`. `before_script` - это набор команд, который выполнится
перед тем, как запустится секция `script`.

Такая копипаста - зло. Джоб с одинаковым `before_script` может быть не две, а десять. Тогда если вам нужно будет поменять что-то в 
`before_script`, то вам нужно будет проследить, что вы внесли одинаковые изменения во все десять джоб. Звучит как ад.

В примере "Стало" мы добавили в наш gitlab-ci якорь `&prepare-template`. Теперь в других частях gitlab-ci-файла мы можем
подставить его при помощи конструкции `<<: *prepare-template`. В место, куда мы подставляем буквально скопируется всё,
что находится внутри `.prepare-template: &prepare-template`. Т.е. после подстановки, например, для джобы `first` мы получим:

```{code-block} yaml
first:
  stage: example
  script:
    - echo "Run first job"
  before_script:
    - echo "Setup!"
    - echo "Before!"
    - echo "Job!"
```

То есть после подстановки эта джоба будет выглядеть ровно так же как джоба из примера "Было".

Но теперь мы ничего не копипастим. Нужно будет поменять `before_script` - поменяем всего в одном месте!

``````{card}
`````{tab-set}
````{tab-item} .gitlab-ci
```{code-block} yaml
image: ubuntu:20.04

stages:
  - qa
  - build

lint:
  stage: qa
  script:
    - echo "run lint"

include:
  - .gitlab-ci/tests-part.yml

build:
  stage: build
  script:
    - echo "Run build"
```
• [ссылка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/blob/include-example/.gitlab-ci.yml) • [ветка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/tree/include-example)
````

````{tab-item} .gitlab-ci/tests-part.yml
```{code-block} yaml
unit_tests:
  stage: qa
  script:
    - echo "run units tests"

integration_tests:
  stage: qa
  script:
    - echo "run integration tests"

load_tests:
  stage: qa
  script:
    - echo "run load tests"
```
• [ссылка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/blob/include-example/.gitlab-ci/tests-part.yml) • [ветка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/tree/include-example)
````
````{tab-item} pipeline
![](assets/ci-examples/12-pipeline.png)

• [ссылка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/pipelines/64) • [ветка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/tree/include-example)

````

`````
CI нашего приложения может сильно разрастись. Из-за этого в .gitlab-ci файлике может стать просто невозможно ориентироваться.
Когда сложно и разраслось, выход обычный - декомпозируем:) 

С этим нам поможет ключевой слово `include`. Мы можно просто
вынести часть из нашего .gitlab-ci файлика в отдельный файлик. А при помощи ключевого слова include
подключить его к 
нашему CI. Как видно из картинки пайплайна, в пайплайне у нас появились стадии, которых не было в `.gitlab-ci.yml`. Они подтянулись
из `.gitlab-ci/tests-part.yml` . При помощи этого ключевого слова можно подтягивать части пайплайна не только из текущего
репозитория, а из любого другого, до которого есть доступ. Подробнее в [`доке`](https://docs.gitlab.com/ee/ci/yaml/includes.html).
``````
``````{card}
`````{tab-set}
````{tab-item} .gitlab-ci
```{code-block} yaml
image: ubuntu:20.04

stages:
  - qa
  - prepare
  - deploy

lint:
  stage: qa
  script:
    - echo "run lint"

tests_pipeline:
  stage: qa
  trigger:
    include:
      - local: .gitlab-ci/tests-pipeline.yml
    strategy: depend

build_pipeline:
  stage: prepare
  trigger:
    include:
      - local: .gitlab-ci/build-pipeline.yml
    strategy: depend
  when: manual

deploy:
  stage: deploy
  script:
    - echo "run deploy"
  needs:
    - build_pipeline
```

• [ссылка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/blob/trigger-example/.gitlab-ci.yml) • [ветка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/tree/trigger-example)
````

````{tab-item} tests-pipeline.yml
```{code-block} yaml
image: ubuntu:20.04

stages:
  - light_tests
  - heavy_tests

unit_tests:
  stage: light_tests
  script:
    - echo "run units tests"

integration_tests:
  stage: light_tests
  script:
    - echo "run integration tests"

load_tests:
  stage: heavy_tests
  script:
    - echo "run load tests"
```

• [ссылка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/blob/trigger-example/.gitlab-ci/tests-pipeline.yml) • [ветка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/tree/trigger-example)

````

````{tab-item} build-pipeline.yml
```{code-block} yaml
image: ubuntu:20.04

stages:
  - build

pre-build:
  stage: build
  script:
    - echo "run pre-build"

build:
  stage: build
  script:
    - echo "run build"

post-build:
  stage: build
  script:
    - echo "run post-build"
```

• [ссылка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/blob/trigger-example/.gitlab-ci/build-pipeline.yml) • [ветка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/tree/trigger-example)

````

````{tab-item} pipeline
![](assets/ci-examples/13-pipeline.gif)

• [ссылка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/pipelines/57) • [ветка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/tree/trigger-example)

````

`````
Иногда из нашего пайплайна можем захотеть выделить подпайплайны. Например, из пайплайна выделить подпайплайн,
который прогоняет тесты.

Или у вас из одного репозитория собираются два микросервиса. Можем захотеть для каждого из них сделать свой пайплайн.

С этим помогает ключевое слово `trigger`, которое будет триггерить какой-то подпайплайн. Ключевое слово `strategy: depend`
означает, что мы дожидаемся завершения этого пайплайна и до этого не будем переходить к следующим стейджам.
``````

```````

```````{dropdown} Artifacts
``````{card}
`````{tab-set}
````{tab-item} .gitlab-ci
```{code-block} yaml
image: ubuntu:20.04

stages:
  - generate
  - use

generate-artifacts:
  stage: generate
  script:
    - echo "Hello world!" > example-artifact.txt
  artifacts:
    paths:
      - example-artifact.txt
    expire_in: 1 day

use-artifacts:
  stage: use
  script:
    - cat  example-artifact.txt
  needs:
    - generate-artifacts
```
• [ссылка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/blob/artifacts/.gitlab-ci.yml) • [ветка](https://gitlab.deepschool.ru/a.kravchuk/ci-examples/-/tree/artifacts?ref_type=heads)
````

`````

В CI-пайплайнах джобы могут оставлять после себя артефакты (файлы и папки). Затем эти артефакты будут доступны последующим
джобам, а так же их можно просто скачать:

![](assets/ci-examples/artifacts.png)

Чтобы джоба оставила после себя артефакт, мы указываем ключевое слово `artifacts`. Так же мы указываем `epire_in` - это время,
через которое артефакты будут удалены.

В этом примере мы сгенерировали в `script` артефакт example-artifact.txt, а в секции `artifacts` мы указали путь до него.
Если бы мы ничего не указвали, то файлик example-artifact.txt пропал бы для нас после окончания джобы. А сейчас
gitlab сохранил его и он доступен в других джобах и просто для скачивания.

В джобе `use-artifacts` мы указали `needs: generate-artifacts`,
 чтобы быть увереными, что артефакт сгенерируется до начала джобы `use-artifacts`. В `script` мы выводим на консоль артефакт, который
 был сгенерирован предыдущей джобы.

``````
```````

## Проверяем себя

```{code-cell} ipython3
:tags: [remove-input]

from jupyterquiz import display_quiz
display_quiz("questions.json", 
             colors={
               '--jq-many-choice-bg': '#256EFF',
               '--jq-multiple-choice-bg': '#256EFF',
               '--jq-mc-button-bg': '#ECECEA',
             }
            )
```