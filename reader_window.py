import tkinter as tk
from tkinter import ttk, messagebox
from database import Database
from utils import TreeViewWithScroll, show_message


class ReaderWindow:
    def __init__(self, parent, username, user_id):
        self.parent = parent
        self.username = username
        self.user_id = user_id
        self.db = Database()
        self.db.connect()

        self.window = tk.Toplevel(parent)
        self.window.title(f"Онлайн-библиотека - Читатель: {username}")
        self.window.geometry("1000x700")
        self.window.state('zoomed')
        self.window.protocol("WM_DELETE_WINDOW", self.on_closing)

        self.setup_ui()

        # Загружаем данные
        self.load_books()
        self.load_my_books()

    def setup_ui(self):
        # Верхняя панель
        top_frame = ttk.Frame(self.window)
        top_frame.pack(fill='x', padx=10, pady=5)

        ttk.Label(top_frame, text=f"Добро пожаловать, {self.username}!",
                  font=('Arial', 14, 'bold')).pack(side='left')

        ttk.Button(top_frame, text="Обновить", command=self.refresh).pack(side='right', padx=5)
        ttk.Button(top_frame, text="Выход", command=self.logout).pack(side='right', padx=5)

        # Создаем вкладки
        self.notebook = ttk.Notebook(self.window)
        self.notebook.pack(fill='both', expand=True, padx=10, pady=10)

        # Вкладка "Каталог книг"
        self.books_tab = ttk.Frame(self.notebook)
        self.notebook.add(self.books_tab, text="📚 Каталог книг")
        self.setup_books_tab()

        # Вкладка "Мои книги"
        self.my_books_tab = ttk.Frame(self.notebook)
        self.notebook.add(self.my_books_tab, text="📖 Мои книги")
        self.setup_my_books_tab()

    def setup_books_tab(self):
        # Поиск
        search_frame = ttk.LabelFrame(self.books_tab, text="Поиск книг")
        search_frame.pack(fill='x', padx=10, pady=10)

        ttk.Label(search_frame, text="Название:").grid(row=0, column=0, padx=5, pady=5)
        self.search_title = ttk.Entry(search_frame, width=30)
        self.search_title.grid(row=0, column=1, padx=5, pady=5)

        ttk.Label(search_frame, text="Автор:").grid(row=0, column=2, padx=5, pady=5)
        self.search_author = ttk.Entry(search_frame, width=30)
        self.search_author.grid(row=0, column=3, padx=5, pady=5)

        ttk.Button(search_frame, text="🔍 Поиск", command=self.search_books).grid(row=0, column=4, padx=10, pady=5)
        ttk.Button(search_frame, text="Показать все", command=self.load_books).grid(row=0, column=5, padx=5, pady=5)

        # Таблица книг
        columns = ('ISBN', 'Название', 'Автор', 'Издательство', 'Год', 'Доступно')
        headings = ('ISBN', 'Название', 'Автор', 'Издательство', 'Год', 'Доступно')

        self.books_table = TreeViewWithScroll(self.books_tab, columns, headings, height=20)
        self.books_table.pack(fill='both', expand=True, padx=10, pady=10)

        # Кнопка выдачи
        button_frame = ttk.Frame(self.books_tab)
        button_frame.pack(fill='x', padx=10, pady=10)

        ttk.Button(button_frame, text="📕 Взять книгу", command=self.take_book).pack(side='left', padx=5)

    def on_closing(self):
        """Обработка закрытия окна"""
        self.db.close()
        self.window.destroy()
        self.parent.destroy()


    def setup_my_books_tab(self):
        # Таблица моих книг
        columns = ('ID', 'Название', 'Автор', 'Дата_выдачи', 'Статус')
        headings = ('ID', 'Название', 'Автор', 'Дата выдачи', 'Статус')

        self.my_books_table = TreeViewWithScroll(self.my_books_tab, columns, headings, height=20)
        self.my_books_table.pack(fill='both', expand=True, padx=10, pady=10)

        # Кнопка возврата
        button_frame = ttk.Frame(self.my_books_tab)
        button_frame.pack(fill='x', padx=10, pady=10)

        ttk.Button(button_frame, text="🔄 Вернуть книгу", command=self.return_book).pack(side='left', padx=5)

    def load_books(self):
        """Загрузка всех книг"""
        query = """
            SELECT К.ISBN, К.Название, 
                   GROUP_CONCAT(А.Фамилия || ' ' || А.Имя, ', ') as Автор,
                   Изд.Название as Издательство, К.Год_издания, К.Доступное_количество
            FROM Книга К
            JOIN Автор_книги АК ON К.ISBN = АК.ISBN
            JOIN Автор А ON АК.ID_Автора = А.ID_Автора
            JOIN Издательство Изд ON К.ID_Издательства = Изд.ID_Издательства
            WHERE К.Доступное_количество > 0
            GROUP BY К.ISBN
            ORDER BY К.Название
        """

        books = self.db.fetch_all(query)

        # Очищаем таблицу
        for item in self.books_table.tree.get_children():
            self.books_table.tree.delete(item)

        for book in books:
            self.books_table.tree.insert('', 'end', values=(
                book['ISBN'], book['Название'], book['Автор'],
                book['Издательство'], book['Год_издания'], book['Доступное_количество']
            ))

    def search_books(self):
        """Поиск книг"""
        title = self.search_title.get().strip()
        author = self.search_author.get().strip()

        query = """
            SELECT К.ISBN, К.Название, 
                   GROUP_CONCAT(А.Фамилия || ' ' || А.Имя, ', ') as Автор,
                   Изд.Название as Издательство, К.Год_издания, К.Доступное_количество
            FROM Книга К
            JOIN Автор_книги АК ON К.ISBN = АК.ISBN
            JOIN Автор А ON АК.ID_Автора = А.ID_Автора
            JOIN Издательство Изд ON К.ID_Издательства = Изд.ID_Издательства
            WHERE 1=1 AND К.Доступное_количество > 0
        """
        params = []

        if title:
            query += " AND К.Название LIKE ?"
            params.append(f"%{title}%")

        if author:
            query += " AND (А.Фамилия LIKE ? OR А.Имя LIKE ?)"
            params.extend([f"%{author}%", f"%{author}%"])

        query += " GROUP BY К.ISBN ORDER BY К.Название"

        books = self.db.fetch_all(query, params)

        for item in self.books_table.tree.get_children():
            self.books_table.tree.delete(item)

        for book in books:
            self.books_table.tree.insert('', 'end', values=(
                book['ISBN'], book['Название'], book['Автор'],
                book['Издательство'], book['Год_издания'], book['Доступное_количество']
            ))

    def load_my_books(self):
        """Загрузка книг читателя"""
        # Сначала получаем ID читателя по логину
        user = self.db.fetch_one("SELECT ID_Читателя FROM Пользователи WHERE Логин = ?", (self.username,))
        if not user or not user['ID_Читателя']:
            return

        reader_id = user['ID_Читателя']

        query = """
            SELECT В.ID_Выдачи, К.Название, 
                   GROUP_CONCAT(А.Фамилия || ' ' || А.Имя, ', ') as Автор,
                   В.Дата_выдачи, В.Статус
            FROM Выдача_книг В
            JOIN Книга К ON В.ISBN = К.ISBN
            JOIN Автор_книги АК ON К.ISBN = АК.ISBN
            JOIN Автор А ON АК.ID_Автора = А.ID_Автора
            WHERE В.Номер_читательского_билета = ? AND В.Статус = 'Выдана'
            GROUP BY В.ID_Выдачи
        """

        books = self.db.fetch_all(query, (reader_id,))

        for item in self.my_books_table.tree.get_children():
            self.my_books_table.tree.delete(item)

        for book in books:
            self.my_books_table.tree.insert('', 'end', values=(
                book['ID_Выдачи'], book['Название'], book['Автор'],
                book['Дата_выдачи'], book['Статус']
            ))

    def take_book(self):
        """Взятие книги"""
        selected = self.books_table.tree.selection()
        if not selected:
            show_message("Ошибка", "Выберите книгу!", "warning")
            return

        item = self.books_table.tree.item(selected[0])
        isbn = item['values'][0]

        # Получаем ID читателя
        user = self.db.fetch_one("SELECT ID_Читателя FROM Пользователи WHERE Логин = ?", (self.username,))
        if not user or not user['ID_Читателя']:
            show_message("Ошибка", "Читатель не найден!", "error")
            return

        reader_id = user['ID_Читателя']

        # Получаем ID сотрудника (библиотекаря) - можно выбрать, или использовать первого
        librarian = self.db.fetch_one("SELECT ID_Сотрудника FROM Персонал LIMIT 1")

        if not librarian:
            show_message("Ошибка", "Нет доступных библиотекарей!", "error")
            return

        # Выдаем книгу
        result = self.db.execute_query("""
            INSERT INTO Выдача_книг (Номер_читательского_билета, ISBN, ID_Сотрудника, Статус)
            VALUES (?, ?, ?, 'Выдана')
        """, (reader_id, isbn, librarian['ID_Сотрудника']))

        if result:
            # Обновляем количество книг
            self.db.execute_query("UPDATE Книга SET Доступное_количество = Доступное_количество - 1 WHERE ISBN = ?",
                                  (isbn,))
            show_message("Успех", "Книга успешно выдана!", "info")
            self.refresh()
        else:
            show_message("Ошибка", "Не удалось выдать книгу!", "error")

    def return_book(self):
        """Возврат книги"""
        selected = self.my_books_table.tree.selection()
        if not selected:
            show_message("Ошибка", "Выберите книгу для возврата!", "warning")
            return

        item = self.my_books_table.tree.item(selected[0])
        loan_id = item['values'][0]
        book_title = item['values'][1]

        if show_message("Подтверждение", f"Вернуть книгу '{book_title}'?", "question"):
            # Обновляем статус выдачи
            self.db.execute_query(
                "UPDATE Выдача_книг SET Статус = 'Возвращена', Дата_возврата = DATE('now') WHERE ID_Выдачи = ?",
                (loan_id,))

            # Возвращаем книгу в доступное количество
            self.db.execute_query("""
                UPDATE Книга SET Доступное_количество = Доступное_количество + 1
                WHERE ISBN = (SELECT ISBN FROM Выдача_книг WHERE ID_Выдачи = ?)
            """, (loan_id,))

            show_message("Успех", "Книга возвращена!", "info")
            self.refresh()

    def refresh(self):
        """Обновление данных"""
        self.load_books()
        self.load_my_books()

    def logout(self):
        """Выход из системы"""
        self.db.close()
        self.window.destroy()
        self.parent.deiconify()