# Используем официальный образ Python
FROM python:3.9-slim

# Устанавливаем зависимости
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Копируем все файлы проекта
COPY . .

# Ожидаем, что init_db.py будет запускать создание таблиц и инициализацию данных
#CMD ["python", "init_db.py"]
