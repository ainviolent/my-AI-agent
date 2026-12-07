# Объяснение Python

Консольный учебный помощник на Python. Он ищет материалы по теме вопроса, передаёт найденные фрагменты в GigaChat и выводит объяснение, пример и тренировочное задание. В день 15 помощник ответил на вопрос о списках Python с моделью `GigaChat-2-Max` от Сбера и библиотекой `gigachat==0.2.4`. Для поиска используется модель `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2`.

Нужен Python 3.12, интернет для первой загрузки модели MiniLM и доступ к API GigaChat для генерации. Команды ниже выполняются из `УП01/AI-Agent`.

## Установка в Ubuntu

```bash
python3 -m venv .venv
./.venv/bin/python -m pip install torch==2.2.2 --index-url https://download.pytorch.org/whl/cpu
./.venv/bin/python -m pip install -r requirements.txt
./.venv/bin/python -m pip check
if [ ! -e .env ]; then cp .env.example .env; fi
```

## Установка в Windows

Команды для PowerShell с установленным Python 3.12:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install torch==2.2.2 --index-url https://download.pytorch.org/whl/cpu
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pip check
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

## Настройки и запуск

В локальном `.env` укажите значение `GIGACHAT_CREDENTIALS` из своего кабинета GigaChat API и `GIGACHAT_SCOPE`, который соответствует вашему доступу. Для личного доступа обычно используется `GIGACHAT_API_PERS`. Для повтора проверки укажите `GIGACHAT_MODEL=GigaChat-2-Max`, если модель доступна вашему аккаунту. Без переменной `GIGACHAT_MODEL` код выбирает `GigaChat-2`. `GIGACHAT_CA_BUNDLE_FILE` можно оставить пустой при наличии файла `certs/russian_trusted_root_ca_pem.crt`. Если сертификат требуется восстановить, загрузите корневой сертификат через официальную документацию GigaChat и задайте путь к локальной копии. Индекс `index.json` уже лежит рядом с `main.py`.

Ubuntu:

```bash
./.venv/bin/python main.py
```

Windows:

```powershell
.\.venv\Scripts\python.exe main.py
```

Попробуйте ввести «Что такое список в Python?» или «Как работает цикл for в Python?». Команда `история` показывает роли сообщений, `очистить` сбрасывает контекст текущего диалога, `выход` завершает программу. При пустом вводе программа просит ввести запрос. Просьба проверить код без фрагмента вызывает уточнение.

## Запуск с готовым кэшем MiniLM

Если MiniLM уже скачана, можно указать папку кэша Hugging Face и отключить запросы к Hugging Face. Например, в учебной ВМ с сохранённым проектом третьего дня:

```bash
export HF_HOME="$HOME/AI-Practice/УП01/AI-Agent/.cache/huggingface"
export HF_HUB_OFFLINE=1
./.venv/bin/python main.py
```

Если модели в кэше нет, для первой загрузки нужен интернет. Без ключа GigaChat можно проверить запуск, пустой ввод, выход и сообщение об ошибке. Чтобы проверить ответы, укажите действующий ключ и тип доступа в локальном `.env`.

## Ограничения

Точность ответа зависит от содержимого справочника. Агент подбирает до трёх фрагментов и передаёт три последние пары сообщений. Запрос к API включает текст вопроса и учебные материалы. Для ввода используйте учебные примеры без паролей и личных данных. `chat_history.txt`, `app.log`, `.env` и кэш модели храните локально. Команды Windows подготовлены по структуре проекта, фактическая проверка проводится в Ubuntu.

## Запуск в Docker

В папке `УП01/AI-Agent` соберите образ. Dockerfile устанавливает PyTorch 2.2.2 для CPU. Остальные зависимости берутся из requirements.txt.

```bash
sudo docker build -t my-ai-agent:1.0 .
sudo docker run -it --name my-ai-run --env-file .env my-ai-agent:1.0
```

Перед запуском подготовьте локальный .env по разделу настроек. При первом запуске нужно дождаться загрузки MiniLM. Для выхода введите «выход». Повторно открыть остановленный контейнер можно командой `sudo docker start -ai my-ai-run`. В отчёт дней 7–8 записаны фактические ответы среды.

## Запуск через Docker Compose

В Ubuntu из папки `УП01/AI-Agent` проверьте `compose.yaml`, соберите образ и запустите агента.

```bash
sudo docker compose config --quiet
sudo docker compose build
sudo docker compose run --rm agent
```

Compose читает настройки из `.env` при каждом запуске. После изменения `.env` запустите новый контейнер. Для проверки введите «Что такое список в Python?», затем «выход». Команда `sudo docker compose ps -a` показывает контейнеры проекта. Параметр `--rm` удаляет контейнер после выхода, образ сохраняется.
