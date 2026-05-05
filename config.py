import os

# Путь к папке проекта
PROJECT_ROOT = r'C:\Users\Dasha\PycharmProjects\ONLINE_LIB\Bibla'

# Путь к файлу базы данных
DATABASE_PATH = os.path.join(PROJECT_ROOT, 'Библиотека.db')  # или 'Biblioteka.db'

print(f"Путь к БД: {DATABASE_PATH}")
print(f"Файл существует: {os.path.exists(DATABASE_PATH)}")