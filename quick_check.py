from database import Database


def check_database():
    """Проверка всех таблиц в БД"""

    db = Database()
    conn = db.connect()

    if conn:
        print("=" * 60)
        print("📊 ПРОВЕРКА БАЗЫ ДАННЫХ")
        print("=" * 60)

        # Список всех таблиц
        tables = db.fetch_all("SELECT name FROM sqlite_master WHERE type='table' ORDER BY name")

        for table in tables:
            table_name = table['name']
            count = db.fetch_one(f"SELECT COUNT(*) as cnt FROM {table_name}")
            print(f"✅ {table_name}: {count['cnt']} записей")

        print("\n" + "=" * 60)
        print("📚 КНИГИ С АВТОРАМИ:")
        print("=" * 60)

        books = db.fetch_all("""
            SELECT К.Название, А.Фамилия, А.Имя, Изд.Название as Издательство, 
                   К.Год_издания, К.Доступное_количество
            FROM Книга К
            JOIN Автор_книги АК ON К.ISBN = АК.ISBN
            JOIN Автор А ON АК.ID_Автора = А.ID_Автора
            JOIN Издательство Изд ON К.ID_Издательства = Изд.ID_Издательства
        """)

        for book in books:
            print(f"  • {book['Название']} - {book['Фамилия']} {book['Имя']} "
                  f"({book['Издательство']}, {book['Год_издания']}) - {book['Доступное_количество']} шт.")

        print("\n" + "=" * 60)
        print("👥 ПОЛЬЗОВАТЕЛИ ДЛЯ ВХОДА:")
        print("=" * 60)

        users = db.fetch_all("SELECT Логин, Роль FROM Пользователи WHERE Активен = 1")
        for user in users:
            print(f"  • {user['Логин']} - {user['Роль']}")

        print("\n💡 Пароли для входа:")
        print("  • admin / admin123 (Администратор)")
        print("  • librarian / lib123 (Библиотекарь)")
        print("  • ivanov / reader123 (Читатель)")
        print("  • petrova / reader123 (Читатель)")

        db.close()
    else:
        print("❌ Не удалось подключиться к БД")


if __name__ == "__main__":
    check_database()