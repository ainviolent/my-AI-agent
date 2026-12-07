# Руководство администратора

Инструкция продолжает [порядок запуска дня 12](../День_12/operation.md).

1. В Ubuntu из `~/projects` получи проект, если папка `my-AI-agent` ещё отсутствует. Затем открой папку агента.

   ```bash
   git clone https://github.com/ainviolent/my-AI-agent.git
   cd my-AI-agent/УП01/AI-Agent
   ```

   На месте должны быть `main.py`, `Dockerfile`, `compose.yaml` и `requirements.txt`.

2. В папке агента проверь Docker и Compose.

   ```bash
   docker --version
   sudo systemctl status docker --no-pager
   sudo docker compose version
   ```

   Docker должен показывать `active (running)`. Команды выводят версии Docker и Compose.

3. В папке агента подготовь настройки и проверь сертификат.

   ```bash
   if [ ! -e .env ]; then cp .env.example .env; fi
   nano .env
   chmod 600 .env
   test -r certs/russian_trusted_root_ca_pem.crt
   ```

   Заполни `GIGACHAT_CREDENTIALS` ключом из своего кабинета. `GIGACHAT_SCOPE` задаёт тип доступа, `GIGACHAT_MODEL` — модель ответов, `GIGACHAT_CA_BUNDLE_FILE` — путь к публичному сертификату. После настройки `.env` доступен владельцу, сертификат читается.

4. В папке агента проверь конфигурацию, собери и запусти проект.

   ```bash
   sudo docker compose config --quiet
   sudo docker compose config --services
   sudo docker compose build
   sudo docker compose run --rm agent
   ```

   Проверка проходит без вывода, список сервисов показывает `agent`. Сборка создаёт `my-ai-agent:1.0`. После запуска введи вопрос о Python и дождись ответа.

5. В запущенном агенте введи «выход». Из той же папки проверь контейнеры и заверши работу Compose.

   ```bash
   sudo docker compose ps -a
   sudo docker compose down
   ```

   Контейнер, созданный с `--rm`, удаляется после выхода. Для повторного запуска снова выполни `sudo docker compose run --rm agent`. После изменений кода или зависимостей сначала выполни `sudo docker compose build`.

6. Перед изменениями сделай [резервную копию по инструкции дня 12](../День_12/recovery.md). Восстанови её в новой папке, заполни локальный `.env` рабочими настройками и проверь ответ агента. Git содержит шаблон `.env.example`. Ключи, история и журналы остаются локально.
