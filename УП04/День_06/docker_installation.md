# Установка Docker

До работы Docker и его служба отсутствовали. Проверка dpkg не нашла конфликтующих пакетов.

```bash
sudo apt update
sudo apt install -y ca-certificates curl
sudo install -m 0755 -d /etc/apt/keyrings
sudo curl -fsSL https://download.docker.com/linux/ubuntu/gpg -o /etc/apt/keyrings/docker.asc
sudo chmod a+r /etc/apt/keyrings/docker.asc
sudo tee /etc/apt/sources.list.d/docker.sources > /dev/null <<EOF_DOCKER
Types: deb
URIs: https://download.docker.com/linux/ubuntu
Suites: noble
Components: stable
Architectures: amd64
Signed-By: /etc/apt/keyrings/docker.asc
EOF_DOCKER
sudo apt update
sudo apt install -y docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
sudo systemctl status docker --no-pager
docker --version
docker compose version
```

В команде подключения репозитория кодовое имя и архитектура были определены командами Ubuntu. Получились noble и amd64. Пакеты установились из официального репозитория. Docker 29.10.0, Compose v5.8.0. Служба active (running). Команды Docker запускал через sudo.
