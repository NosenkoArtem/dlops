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

# Ansible

## Что хотим

Мы собрали docker-образ и научились запускать docker-контейнер. Проблема в том, что запущенный контейнер нужен не на нашем
компьютере, а на каком-то удаленном сервере.

Мы можем прожать руками примерно такую последовательность команд:

```bash
ssh my_name@remote.server

docker pull dockerhub.your.company/your-image:and-tag
docker run -d -p 80:80 your-image:and-tag
```

Вроде всего три команды. Но мы забыли, например, про переменные окружения. С ними будет как-то так:

```bash
ssh my_name@remote.server

docker pull dockerhub.your.company/your-image:and-tag
docker run -d -p 80:80 -e VAR1=value1 -e VAR2=value2 ... -e VAR100=value100 your-image:and-tag
```

После этого примера точно должно было отпасть желание каждый релиз заходить на сервер и выставлять все сто переменных 🙂

Ещё команд может быть не две, а двадцать. И серверов не один, а пять.
А теперь представьте, что вам в 5 утра звонят и говорят, что приложение упало и нужно СРОЧНО его перезапустить.

Осилите спросони быстро и без ошибок столько вбить? Я - нет :)

```{note}
Нам нужно автоматизировать очень простую вещь:

1. Зайти на сервер
2. Выполнить на нем команды с нужными аргументами
```

С этим нам поможет Ansible.


## Ansible

Ansible - это инструмент для автоматизации инфраструктуры. Сегодня мы будем использовать его
как программу, которая умеет заходить на сервера и выполнять на них команды. Это инструмент с большим количеством
возможностей, но мы не DevOps'ы и для наших нужд понадобится узнать совсем немного 🙂

Верхнеуровнево всё выглядит как-то так

![](assets/ansible.png)

Есть компьютер, на котором мы запускаем ansible. И при помощи некоторых `playbook`'ов и `inventory` мы описываем,
на какие сервера нам нужно зайти и какие команды (задачи) выполнить.

Playbook - это `.yaml`-файл, в котором мы указываем, какие команды мы хотим выполнить на сервере.

Inventory - это `.ini`-файл, в котором мы описываем, какие у нас есть сервера и различные переменные для этих серверов.

Давайте напишем свой hello-world на ansible и утрясём все новые слова 🙂


Для начала установим ansible:

```bash
pip install ansible
```

````{dropdown} Потом проложим путь на сервер


```bash
ssh <username>@<server_ip>
# и вводим пароль
```

Заведем ssh-ключ для сервера

[Как сгенерировать ssh-ключ](https://selectel.ru/blog/tutorials/how-to-generate-ssh/)

Далее нужно добавить публичную часть ключа на сервер:
```bash
ssh-copy-id -i /path/to/your/id_rsa.pub <username>@<server_ip>
```

Теперь можно проверить, что на сервер стало пускать без пароля.

````

Примеры для этого гайда лежат в [репозитории](https://gitlab.deepschool.ru/a.kravchuk/ansible-hello-world). Каждая ветка - 
отдельный пример.
Можно его клонить, переключаться между ветками и изучать примеры.

Дальше в примерах будет идти каруселька с кодом/скринами, а под ней небольшое описание.

```````{dropdown} Здороваемся с сервером
``````{card}
`````{tab-set}
````{tab-item} inventory
```{code-block} ini
[deepschool_host]
91.206.15.25

[all:vars]
common_part = "hello world"

[deepschool_host:vars]
ansible_user = artem
playbook_dest = /home/{{ ansible_user }}/playbooks
deepschool_part = "deepschlool!"
```

• [Ссылка](https://gitlab.deepschool.ru/a.kravchuk/ansible-hello-world/-/blob/hello-world/inventory.ini) • [Ветка](https://gitlab.deepschool.ru/a.kravchuk/ansible-hello-world)

В квадратных скобках `[deepschool_host]` мы завели имя сервера и ниже написали его IP-адрес. При желании мы можем 
написать здесь много серверов.

Далее при помощи `[<hostname>:vars]` мы указываем переменные, которые будут определены к серверу `<hostname>`. 
Слово `all` означает, что переменные будут определены для всех серверов.

`ansible_user` - это переменная для ansible. Это пользователь, под которым ansible будет заходить на сервер. У
меня имя пользователя artem, а вам нужно поменять на своё.

Разберем строчку `playbook_dest = /home/{{ ansible_user }}/playbooks`:

В ней (и в целом в ansible) используется [jinja](https://jinja.palletsprojects.com)-шаблонизация. Внутри фигурных скобок
мы делаем подстановку переменной `ansible_user`, которую объявили выше. Т.е. при подстановке в шаблон в итоге получится
строка `/home/artem/playbooks`.

````

````{tab-item} playbook-run

```{code-block} yaml

- hosts: deepschool_host
  tasks:
    - name: create workdir
      file:
        path: '{{ playbook_dest }}'
        state: directory
        owner: '{{ ansible_user }}'
      tags: [ 'prepare' ]

    - name: create script
      template:
        dest: '{{ playbook_dest }}/my_script.sh'
        src: 'my_script.sh'
        mode: 0755
      tags: [ 'prepare' ]

    - name: run script
      command: '{{ playbook_dest }}/my_script.sh'
```
• [Ссылка](https://gitlab.deepschool.ru/a.kravchuk/ansible-hello-world/-/blob/hello-world/playbook-run.yaml) • [Ветка](https://gitlab.deepschool.ru/a.kravchuk/ansible-hello-world)

В playbook'ах мы описываем список задач, которые хотим выполнить на сервере.

В `hosts` указываем список серверов, на которых хотим выполнить команды. У нас он всего один, поэтому передаем его.
Заметим, что это тот самый deepschool_host из `inventory.ini`. 

Далее в `tasks` мы описываем задачи, которые хотим выполнить на сервере. Каждой задаче в `name` даем имя.

Задача `create workdir` создаст нам папку (`state: directory`), по пути `playbook_dest` (который мы объявили в `inventory.ini`), 
а владельцем папки будет наш пользователь `ansible_user`,  которого мы тоже объявили в `inventory.ini`.

Задача `create script` раскрывает, как можно в ansible перетаскивать файлы из локального компьютера на удаленный сервер и выполнять
в них подстановку переменных.

Мы перетащили шаблон по пути `my_script.sh` (содержание шаблона можно посмотреть в следующей вкладке) на сервер по пути
 `{{ playbook_dest }}/my_script.sh` и ansible выполнит в нем
подстановку переменных. Также при помощи `mode` мы установили права на файл.

В задаче `run script` мы будем запустим наш скрипт, который мы перетащили (и подставили все переменные) на предыдущем этапе.

````

````{tab-item} my_script

```{code-block} bash
#!/bin/bash

echo {{ common_part }} {{ deepschool_part }} >> {{ playbook_dest }}/result.txt
```
• [Ссылка](https://gitlab.deepschool.ru/a.kravchuk/ansible-hello-world/-/blob/hello-world/my_script.sh) • [Ветка](https://gitlab.deepschool.ru/a.kravchuk/ansible-hello-world)

Это скрипт, который мы хотим выполнить на удаленном сервере. Но прелесть ещё в том, что в этом скрипте мы тоже можем
писать код, используя jinja-шаблонизацию. Ansible сам подставит переменные в нужные места.

При помощи этого скрипта мы запишем в файл по пути `/home/artem/playbooks/result.txt` предложение hello world deepschool!. 
Переменные для подстановки в содержание файла и путь до файла у нас возьмутся из `inventory.ini`

```{important}
Этот `#!/bin/bash` важно не забывать ставить в шаблонах, иначе ansible не разберется и упадет.

```
````
`````
``````

Мы собрали всё, что нужно. Время запускать!

```bash
ansible-playbook -i inventory.ini playbook-run.yaml
```

Мы сообщаем, какой playbook нужно проиграть (извините за каламбур, но он не мой, а из мира ansible 🙂) и через `-i` 
передаем inventory-конфиг.

Теперь можете зайти на сервер и увидеть, что файлик с нужным содержанием лежит там, где мы ожидаем. 

```{note}
Заметьте, мы вроде научились запускать простой hello-world, но уже почти покрыли все наши потребности!

1. По команде программа (а не мы руками!) зашла на удаленный сервер.
2. И выполнила произвольную команду. В нашем примере это простой hello-world, но ведь никто не запрещает написать нам в
наш bash-скрипт что-то более сложное.

Если теперь в 5 утра нам нужно срочно передеплоить приложение, то это будет делаться всего одной простой командой. И мы будем
уверены, что ничего не напутали как в случае, если бы мы руками проставляли все переменные.
```

````{note}
Если ваш приватный ключ лежит не в папке `~/.ssh/`, то нужно передать путь до него:
```{code-block} bash
ansible-playbook -i inventory.ini playbook-run.yaml --key_file <path/to/private/key>
```
````

В `playbook-run.yaml` есть еще одно ключевое слово, которое мы не разобрали. Это `tags`. Каждой задаче можно присвоить список тегов.

А затем, например, можно выполнить только определенные из них:

```bash
ansible-playbook -i inventory.ini --tags "prepare" playbook-run.yaml
```

Теперь у нас выполнятся только задачи `create workdir` и `create script`, у которых проставлен тег prepare.

Теги перечисляются через запятую. Т.е. если бы у нас их было несколько, то мы написали бы "prepare, run, clean, etc".

Или можно наоборот пропустить определенные теги:

```bash
ansible-playbook -i inventory.ini --skip-tags "prepare" playbook-run.yaml
```

В таком случае у нас выполнится только задача `run script`, потому что у нее не проставлен тег prepare.

```````

```````{dropdown} Прибираемся за собой

Мы пришли на удаленный сервер, намусорили там своими файлами и ушли. Некрасиво. Давайте приберемся 🙂

Добавим файлики `playbook-clean.yaml` и `clean.sh`:

``````{card}
`````{tab-set}
````{tab-item} playbook-clean
```{code-block} yaml
- hosts: deepschool_host
  tasks:
    - name: create workdir
      file:
        path: '{{ playbook_dest }}'
        state: directory
        owner: '{{ ansible_user }}'
      tags: [ 'prepare' ]

    - name: create clean script
      template:
        dest: '{{ playbook_dest }}/clean.sh'
        src: 'clean.sh'
        mode: 0755
      tags: [ 'prepare' ]

    - name: run clean script
      command: "{{ playbook_dest }}/clean.sh"
      ignore_errors: true
      tags: [ 'clean' ]
```
• [Ссылка](https://gitlab.deepschool.ru/a.kravchuk/ansible-hello-world/-/blob/clean/playbook-clean.yaml) • [Ветка](https://gitlab.deepschool.ru/a.kravchuk/ansible-hello-world/-/tree/clean)

Все команды ровно такие же, как в предыдущем примере, просто мы перетаскиваем и выполняем другой (clean) скрипт.
````

````{tab-item} clean
```{code-block} bash
#!/bin/bash

set -ue

rm -rf {{ playbook_dest }}
```
• [Ссылка](https://gitlab.deepschool.ru/a.kravchuk/ansible-hello-world/-/blob/clean/clean.sh) • [Ветка](https://gitlab.deepschool.ru/a.kravchuk/ansible-hello-world/-/tree/clean)

Не стесняясь сносим всю папку 🙂

````

`````
``````

Теперь приберемся!

```bash
ansible-playbook -i inventory.ini playbook-clean.yaml
```
Можно зайти на сервер и проверить, что наша папка, в которую мы таскали файлы, удалилась.

```{note}
Важно убираться после себя 🙂 В нашем случае мы убрали за собой файлики, которые ничего не весят.
Но в реальных задачах мы можем оставлять после себя

1. Тяжелые Docker-образы
2. Какие-то данные
3. Приложения, которые нам уже не нужны, но они крутятся на сервере  и отъедают ресурсы

Из уважения к другим пользователям нужно всё это за собой убрать. И можно не делать `docker prune`, `rm -rf my_data`, ...
каждый раз руками, а засунуть всю очистку в отдельный playbook.
```
```````

```````{dropdown} Подставляем переменные

Пусть мы написали ansible playbook, который заходит на сервер и запускает docker-контейнер с нашим приложением.

А значит у нас где-то должна быть ссылка на docker-образ.

Один из вариантов - написать эту ссылку прямо в inventory-файле:

```{code-block} ini
[my_host:vars]
docker_image = docker-hub.your-company/your-image:with-tag
```

Но приложение может изменяться, а значит может меняться и тег у образа.

В таком случае каждый раз заходить в inventory и руками менять ссылку на образ не очень хорошо. Хотя бы потому, что
в будущем мы не будем запускать ansible руками, а будем делать это автоматически в gitlab-CI 🙂

В [новой](https://gitlab.deepschool.ru/a.kravchuk/ansible-hello-world/-/tree/variables) ветке поменяем только 
`my_script.sh` и `inventory.ini`:


``````{card}
`````{tab-set}
````{tab-item} inventory
```{code-block} ini
[deepschool_host]
91.206.15.25

[deepschool_host:vars]
ansible_user = artem
playbook_dest = /home/{{ ansible_user }}/playbooks
```
• [Ссылка](https://gitlab.deepschool.ru/a.kravchuk/ansible-hello-world/-/blob/variables/inventory.ini) • [Ветка](https://gitlab.deepschool.ru/a.kravchuk/ansible-hello-world/-/tree/variables)

Здесь для нас ничего нового, мы просто удалили ненужные переменные из прошлых примеров.
````
````{tab-item} my_script
```{code-block} bash
#!/bin/bash

echo {{ app_name }} {{ app_version }} >> {{ playbook_dest }}/result.txt
```
• [Ссылка](https://gitlab.deepschool.ru/a.kravchuk/ansible-hello-world/-/blob/variables/my_script.sh) • [Ветка](https://gitlab.deepschool.ru/a.kravchuk/ansible-hello-world/-/tree/variables)


А вот здесь уже есть кое-что интересное. Можно заметить, что переменные `app_name` и `app_version` мы не объявляли
в `inventory.ini`. Откуда они возьмутся поймем чуть ниже.
````
`````
``````

Переменные `app_name` и `app_version` передаются очень просто:

```{code-block} bash
ansible-playbook -i inventory.ini playbook-run.yaml -e app_name=my_app -e app_version=v001
```

Теперь на сервере в файлике result.txt у нас будет лежать строчка `my_app v001`. Шик!

Часто эти переменные не хардкодятся руками, а берутся из других переменных окружения, т.е. как-то так:

```{code-block} bash
export APP_NAME=my_new_app
export APP_VERSION=v002

ansible-playbook -i inventory.ini playbook-run.yaml -e app_name=${APP_NAME} -e app_version=${APP_VERSION}
```
```````

На этих трёх несложных примерах мы на самом деле покрыли все наши потребности. 

1. Можем зайти на сервер автоматически? Да!
2. Можем выполнить на нем произвольную команду? Да!
3. Можем всё это дело гибко конфигурировать? Да, переменные в помощь!

Осталось только всё это дело подружить с gitlab-CI, чтобы вам не приходилось прожимать даже команду `ansible playbook`, но об
этом мы расскажем в лекции 😉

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