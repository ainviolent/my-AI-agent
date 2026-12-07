# День 15. Обновление библиотеки и модели

Работал в ВМ УП04-Ubuntu (`ubuntu-server`) с Ubuntu Server 24.04.5 LTS и типом виртуализации `oracle`. Рабочая папка проекта — `/home/zakutnyi/projects/my-AI-agent/УП01/AI-Agent`. В исходном контейнере были Python 3.12.16 и `gigachat` 0.2.3. Агент использовал модель `GigaChat-2`.

## Исходная проверка и резервная копия

```bash
sudo docker compose build
sudo docker compose run --rm agent
sudo docker compose run --rm --entrypoint python agent -m pip check
```

Сборка и проверка зависимостей прошли. На первый вопрос «Что такое список в Python?» агент вывел ошибку. Отдельная проверка API показала 10 доступных моделей и успешный вызов `chat_parse`. При повторном запуске агент объяснил списки, привёл пример и дал упражнение. В конце программа показала один успешный обмен.

Записал исходный коммит `acfc41e61695985508f93eaf08c653256d7d1ad8`. Сохранил `requirements.txt`, `main.py`, `compose.yaml` и локальный `.env` в `/home/zakutnyi/up04-backup.EjhaeN`. Для папки установил права `700`, для копии `.env` — `600`.

```bash
BACKUP=$(mktemp -d "$HOME/up04-backup.XXXXXX")
chmod 700 "$BACKUP"
cp requirements.txt main.py compose.yaml "$BACKUP/"
install -m 600 .env "$BACKUP/.env"
sudo docker image tag my-ai-agent:1.0 my-ai-agent:before-update
```

Фактические версии библиотек записал командой `pip freeze` в исходном контейнере. [versions-before.txt](versions-before.txt)

## Обновление и ответ агента

Для обновления выбрал `gigachat`, через которую агент обращается к GigaChat. Команда `sudo docker compose run --rm --entrypoint python agent -m pip index versions gigachat` показала версию 0.2.4. В `requirements.txt` заменил `gigachat==0.2.3` на `gigachat==0.2.4`.

При первой сборке Docker не смог подключиться к Docker Hub. В журнале появилась ошибка `no route to host`. Командой `cp "$BACKUP/requirements.txt" .` вернул исходные зависимости и пересобрал старый образ. Затем ещё раз изменил версию на 0.2.4. Сборка и `pip check` прошли. В первой пробе команда передачи текста не доставила вопрос агенту. Исправил способ ввода и повторил запуск с тем же вопросом. Агент ответил, показал один успешный обмен и завершился с кодом `0`.

Из полученного через API списка выбрал `GigaChat-2-Max`. В локальном `.env` изменил только значение `GIGACHAT_MODEL`. Запустил `sudo docker compose run --rm agent` и снова спросил «Что такое список в Python?». Агент ответил с новой моделью. В конце был один успешный обмен и код завершения `0`.
