# Объяснение Python

Консольный помощник по Python. По учебному вопросу он ищет до трёх фрагментов в SQLite и передаёт их GigaChat для ответа с источниками. По просьбе посчитать время занятий он выбирает инструмент practice_minutes.

## Запуск

Выполняйте команды из этой папки. Нужен Python 3.12. Подготовьте виртуальное окружение и установите зависимости.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pip check
if [ ! -e .env ]; then cp .env.example .env; fi
```

Команда копирования предназначена для первой настройки. В локальном файле .env заполните GIGACHAT_CREDENTIALS и GIGACHAT_SCOPE. GIGACHAT_MODEL можно задать отдельно. По умолчанию используется GigaChat-2. Для GigaChat используется публичный корневой сертификат в certs. GIGACHAT_CA_BUNDLE_FILE задают при другом расположении сертификата.

```bash
python store.py
python check_models.py
python main.py
```

При первом запуске store.py можно создать базу вручную в SQLiteStudio или Letos. Имя файла knowledge_base.db, папка та же, что у main.py. Создание таблицы и загрузка текстов выполняются в store.py. Для проверки можно ввести «Какие числа даёт range(2, 8, 2)?». После изменения текстов снова запустите store.py.

## Команды и файлы

- main.py запускает цикл диалога из main_before_day13.py.
- store.py создаёт chunks и ищет фрагменты по TF-IDF.
- rag.py собирает найденные тексты и запрашивает ответ у GigaChat.
- tools.py проверяет название инструмента и аргументы, затем вызывает поиск или считает минуты.
- knowledge содержит исходные учебные тексты.
- В диалоге доступны «история», «очистить» и «выход».

Поиск по словам может пропустить синонимы или найти лишний фрагмент. Для генерации и выбора инструмента нужен доступ к GigaChat. .env, журналы и историю храните локально. Базу можно повторно собрать из текстов с помощью store.py.

## Запуск в Docker

Подготовьте `.env` в папке агента. После проверки доступа к Docker выполните команды ниже из этой же папки.

```bash
docker info
docker compose version
touch knowledge_base.db
docker compose config --quiet
docker compose config --services
docker compose build
docker compose run --rm --entrypoint python agent store.py
docker compose run --rm agent
```

Файл базы подключается как `/app/knowledge_base.db`. Проверьте два запроса из протокола и повторный запуск с тем же файлом базы. В учебной ВМ `docker info` без `sudo` вернула `permission denied`. Проверка контейнера ждёт разрешённого преподавателем доступа к Docker.

[Результаты испытаний](report.md)
