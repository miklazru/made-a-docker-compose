from sqlalchemy import create_engine, Column, Integer, String, text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os
import time

# Создаем базу и сессию
Base = declarative_base()

class User(Base):
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True, index=True)
    login = Column(String, index=True)
    email = Column(String, index=True)
    hashed_password = Column(String)

# Подключение к базе данных
DATABASE_URL = "postgresql://postgres:postgres@db:5432/postgres"
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Пытаемся подключиться несколько раз, если база еще не готова
max_retries = 5
for attempt in range(max_retries):
    try:
        # Попытка создать таблицы и подключиться
        Base.metadata.create_all(bind=engine)
        break
    except Exception as e:
        if attempt < max_retries - 1:
            print(f"Ошибка подключения, повторная попытка... Попытка {attempt + 1}/{max_retries}")
            time.sleep(5)
        else:
            print(f"Не удалось подключиться к базе данных: {e}")
            raise

# Добавление тестовых данных из SQL файлов
sql_files_path = "../db/docker-entrypoint-initdb.d"  # Путь к папке с SQL файлами внутри контейнера
for filename in os.listdir(sql_files_path):
    if filename.endswith(".sql"):
        sql_file_path = os.path.join(sql_files_path, filename)
        with open(sql_file_path, "r") as f:
            sql_commands = f.read()
            with engine.connect() as connection:
                connection.execute(text(sql_commands))  # Используем text() для выполнения

# Вставляем тестовые данные через SQLAlchemy
db = SessionLocal()
try:
    if db.query(User).count() == 0:
        users = [
            User(login='pavel', email='a@gmail.com', hashed_password='password1hash'),
            User(login='yura', email='b@gmail.com', hashed_password='password2hash')
        ]
        db.add_all(users)
        db.commit()
finally:
    db.close()

