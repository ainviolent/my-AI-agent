# Запуск и обслуживание агента

1. В Ubuntu из `~/projects` получи проект, если его ещё нет.

   ```bash
   git clone https://github.com/ainviolent/my-AI-agent.git
   cd my-AI-agent/УП01/AI-Agent
   ```

   В открытой папке должны быть `main.py`, `Dockerfile`, `compose.yaml` и `requirements.txt`.

2. Оставаясь в папке агента, проверь Docker и Compose.

   ```bash
   docker --version
   sudo systemctl is-active docker
   sudo docker compose version
   ```

   Служба должна показать `active`. Docker и Compose выведут свои версии.

3. Из папки агента создай `.env`, если файла ещё нет. Заполни ключ `GIGACHAT_CREDENTIALS`, выбери подходящий `GIGACHAT_SCOPE` и модель `GIGACHAT_MODEL`. При необходимости укажи путь к публичному сертификату в `GIGACHAT_CA_BUNDLE_FILE`.

   ```bash
   if [ ! -e .env ]; then cp .env.example .env; fi
   nano .env
   chmod 600 .env
   ```

   После сохранения `.env` доступен владельцу. Пример настроек для репозитория остаётся в `.env.example`.

4. В папке агента проверь конфигурацию, собери образ и запусти консоль.

   ```bash
   sudo docker compose config --quiet
   sudo docker compose build
   sudo docker compose run --rm agent
   ```

   Проверка конфигурации проходит без вывода. Сборка создаёт `my-ai-agent:1.0`, запуск открывает ввод. Введи «Что такое список в Python?». Агент выведет объяснение и пример. Для завершения введи «выход».

5. В папке агента заверши работу Compose и проверь список контейнеров.

   ```bash
   sudo docker compose down
   sudo docker compose ps -a
   ```

   Сеть проекта удаляется. После выхода список контейнеров пуст, образ остаётся. После изменения кода или зависимостей выполни `sudo docker compose build` и запусти агента снова. После изменения `.env` достаточно нового запуска.
