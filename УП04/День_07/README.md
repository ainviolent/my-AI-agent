# День 7. Сборка образа агента

Работал в УП04-Ubuntu на Ubuntu Server 24.04.5 LTS. Проверил Docker 29.10.0. Служба работала, контейнер hello-world вывел приветствие. Python в Ubuntu — 3.12.3, внутри образа — 3.12.16.

В папке УП01/AI-Agent создал Dockerfile. Он берёт python:3.12-slim, задаёт рабочую папку /app, включает вывод без задержки, устанавливает зависимости, копирует проект и запускает python main.py.

В .dockerignore исключил виртуальные окружения, .env и его варианты, Git, кэш Python, журналы, историю диалога, файлы .pem и .key. Шаблон .env.example и публичный сертификат .crt оставил. Отдельно проверил образ. В нём нет локальных .env, .venv и chat_history.txt. Сертификат доступен.

Команда из папки агента

```bash
sudo docker build -t my-ai-agent:1.0 .
sudo docker images my-ai-agent
sudo docker run --rm --entrypoint python my-ai-agent:1.0 --version
```

При первой попытке загрузка зависимости с files.pythonhosted.org прервалась с ReadTimeoutError. После согласования в Dockerfile добавил установку PyTorch 2.2.2 для CPU по README агента. Остальные зависимости установились из requirements.txt. Повторная сборка завершилась с кодом 0. Получился образ my-ai-agent:1.0 с ID 4d0439151a9a.
