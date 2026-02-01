# Используем официальный образ Python 3.10
FROM python:3.10-slim

# Установка зависимостей ОС
RUN apt-get update && \
    apt-get install -y wget gnupg unzip && \
    rm -rf /var/lib/apt/lists/*

# Установка Google Chrome
RUN wget -q -O - https://dl.google.com/linux/linux_signing_key.pub | apt-key add - && \
    echo "deb [arch=amd64] http://dl.google.com/linux/chrome/deb/ stable main" >> /etc/apt/sources.list.d/google-chrome.list && \
    apt-get update && \
    apt-get install -y google-chrome-stable && \
    rm -rf /var/lib/apt/lists/*

# Установка ChromeDriver
COPY get_chromedriver.py /tmp/get_chromedriver.py
RUN python3 /tmp/get_chromedriver.py && \
    chmod +x /usr/local/bin/chromedriver

# Установка Python-зависимостей
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Рабочая директория
WORKDIR /app

# Копируем тесты
COPY . .

# Запуск тестов по умолчанию
CMD ["pytest", "test_saucedemo_login.py", "--alluredir=./allure-results", "-v"]