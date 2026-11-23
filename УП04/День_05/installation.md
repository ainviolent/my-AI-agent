# Установка инструментов

`sudo -v` завершилась с кодом 0. Git 2.43.0 уже стоял, поэтому устанавливать его повторно не пришлось.

```bash
sudo apt update
sudo apt install -y python3 python3-pip python3-venv
python3 -m venv .venv
source .venv/bin/activate
python -m pip install torch==2.2.2 --index-url https://download.pytorch.org/whl/cpu
python -m pip install -r requirements.txt
python -m pip list
python -m pip check
```

Ubuntu подтвердила, что системные пакеты Python, pip и venv уже установлены. Для проекта создал новое окружение. `which python` показала путь внутри `.venv`. Для PyTorch взял сборку для процессора, как указано в README. Установка завершилась с кодом 0. Итог проверки — `No broken requirements found.`

Ошибок установки не было. При запуске возникли ошибки настройки GigaChat. Они записаны в deployment.md.
