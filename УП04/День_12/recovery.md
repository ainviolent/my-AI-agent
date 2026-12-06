# Резервное копирование и восстановление

Архив нужен, чтобы собрать тот же проект после сбоя. В него входят файлы агента из сохранённой версии Git, параметры Compose, список зависимостей, индекс и публичный сертификат. Локальный `.env`, журналы и история хранятся отдельно. В репозитории есть безопасный шаблон `.env.example`.

В Ubuntu из папки `УП01/AI-Agent` проверь отслеживаемые файлы. Убедись, что Git исключает `.env`, ключи и историю. Если `agent-day11.tar.gz` уже существует, подставь новое имя архива в команды сохранения и восстановления.

```bash
git status --short
git ls-files -- .
ROOT=$(git rev-parse --show-toplevel)
mkdir -p ~/up04-backup
chmod 700 ~/up04-backup
git -C "$ROOT" rev-parse --short HEAD
git -C "$ROOT" archive --format=tar.gz -o ~/up04-backup/agent-day11.tar.gz HEAD УП01/AI-Agent
tar -tzf ~/up04-backup/agent-day11.tar.gz
```

Сохрани номер версии Git и путь к архиву.

Распакуй архив в новую папку. Так исходный проект останется доступен.

```bash
RESTORE=$(mktemp -d ~/up04-restore.XXXXXX)
tar -xzf ~/up04-backup/agent-day11.tar.gz -C "$RESTORE"
cd "$RESTORE/УП01/AI-Agent"
ls -la
cp .env.example .env
nano .env
chmod 600 .env
```

Заполни локальный `.env` рабочими настройками из своего кабинета. В восстановленном `compose.yaml` можно задать тег `my-ai-agent:restore-test`, чтобы тестовая сборка получила отдельное имя.

В восстановленной папке проверь конфигурацию и запусти тестовый проект.

```bash
sudo docker compose -p up04-restore config --quiet
sudo docker compose -p up04-restore build
sudo docker compose -p up04-restore run --rm agent
sudo docker compose -p up04-restore down
```

При запуске введи учебный вопрос и дождись ответа. Заверши через «выход». Команда `down` удалит сеть тестового проекта. Архив и рабочие ключи оставь локально.
