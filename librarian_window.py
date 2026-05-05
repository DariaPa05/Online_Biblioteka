import tkinter as tk
from tkinter import ttk, messagebox
from database import Database
from utils import TreeViewWithScroll, show_message


class LibrarianWindow:
    def __init__(self, parent, username, user_id):
        self.parent = parent
        self.username = username
        self.user_id = user_id
        self.db = Database()
        self.db.connect()

        self.window = tk.Toplevel(parent)
        self.window.title(f"Онлайн-библиотека - Библиотекарь: {username}")
        self.window.geometry("1200x700")
        self.window.state('zoomed')

        # Обработчик закрытия окна (крестик)
        self.window.protocol("WM_DELETE_WINDOW", self.on_closing)

        self.setup_ui()

        # Загружаем данные
        self.load_books()
        self.load_readers()
        self.load_loans()

    def on_closing(self):
        """Обработка закрытия окна крестиком - показываем окно входа"""
        self.db.close()
        self.window.destroy()
        self.parent.deiconify()  # Показываем окно входа

    def logout(self):
        """Выход из системы - возврат к окну входа"""
        self.db.close()
        self.window.destroy()
        self.parent.deiconify()  # Показываем окно входа

    # Остальные методы остаются без изменений...
    def setup_ui(self):
        # Верхняя панель
        top_frame = ttk.Frame(self.window)
        top_frame.pack(fill='x', padx=10, pady=5)

        ttk.Label(top_frame, text=f"Библиотекарь: {self.username}",
                  font=('Arial', 14, 'bold')).pack(side='left')

        ttk.Button(top_frame, text="Обновить", command=self.refresh).pack(side='right', padx=5)
        ttk.Button(top_frame, text="Выход", command=self.logout).pack(side='right', padx=5)

        # Создаем вкладки
        self.notebook = ttk.Notebook(self.window)
        self.notebook.pack(fill='both', expand=True, padx=10, pady=10)

        # Вкладка "Книги"
        self.books_tab = ttk.Frame(self.notebook)
        self.notebook.add(self.books_tab, text="📚 Книги")
        self.setup_books_tab()

        # Вкладка "Читатели"
        self.readers_tab = ttk.Frame(self.notebook)
        self.notebook.add(self.readers_tab, text="👥 Читатели")
        self.setup_readers_tab()

        # Вкладка "Выдача книг"
        self.loans_tab = ttk.Frame(self.notebook)
        self.notebook.add(self.loans_tab, text="📕 Выдача книг")
        self.setup_loans_tab()

    def setup_books_tab(self):
        # Форма добавления книги
        add_frame = ttk.LabelFrame(self.books_tab, text="Добавить новую книгу")
        add_frame.pack(fill='x', padx=10, pady=10)

        fields = [
            ('ISBN:', 'isbn_entry', 0), ('Название:', 'title_entry', 1),
            ('Год издания:', 'year_entry', 2), ('Количество:', 'quantity_entry', 3),
            ('Издательство:', 'publisher_combo', 4), ('Автор:', 'author_combo', 5)
        ]

        for label, attr, col in fields:
            ttk.Label(add_frame, text=label).grid(row=0, column=col * 2, padx=5, pady=5)

        self.isbn_entry = ttk.Entry(add_frame, width=25)
        self.isbn_entry.grid(row=0, column=1, padx=5, pady=5)

        self.title_entry = ttk.Entry(add_frame, width=30)
        self.title_entry.grid(row=0, column=3, padx=5, pady=5)

        self.year_entry = ttk.Entry(add_frame, width=10)
        self.year_entry.grid(row=0, column=5, padx=5, pady=5)

        self.quantity_entry = ttk.Entry(add_frame, width=10)
        self.quantity_entry.grid(row=0, column=7, padx=5, pady=5)
        self.quantity_entry.insert(0, "1")

        # Загружаем издательства и авторов
        publishers = self.db.fetch_all("SELECT ID_Издательства, Название FROM Издательство")
        self.publisher_combo = ttk.Combobox(add_frame, values=[p['Название'] for p in publishers], width=20)
        self.publisher_combo.grid(row=0, column=9, padx=5, pady=5)

        authors = self.db.fetch_all("SELECT ID_Автора, Фамилия || ' ' || Имя as ФИО FROM Автор")
        self.author_combo = ttk.Combobox(add_frame, values=[a['ФИО'] for a in authors], width=20)
        self.author_combo.grid(row=0, column=11, padx=5, pady=5)

        ttk.Button(add_frame, text="➕ Добавить книгу", command=self.add_book).grid(row=0, column=12, padx=10, pady=5)

        # Таблица книг
        columns = ('ISBN', 'Название', 'Авторы', 'Издательство', 'Год', 'Доступно')
        headings = ('ISBN', 'Название', 'Авторы', 'Издательство', 'Год', 'Доступно')

        self.books_table = TreeViewWithScroll(self.books_tab, columns, headings, height=15)
        self.books_table.pack(fill='both', expand=True, padx=10, pady=10)

    def setup_readers_tab(self):
        # Форма добавления читателя
        add_frame = ttk.LabelFrame(self.readers_tab, text="Зарегистрировать нового читателя")
        add_frame.pack(fill='x', padx=10, pady=10)

        ttk.Label(add_frame, text="Фамилия:").grid(row=0, column=0, padx=5, pady=5)
        self.reader_lastname = ttk.Entry(add_frame, width=20)
        self.reader_lastname.grid(row=0, column=1, padx=5, pady=5)

        ttk.Label(add_frame, text="Имя:").grid(row=0, column=2, padx=5, pady=5)
        self.reader_firstname = ttk.Entry(add_frame, width=20)
        self.reader_firstname.grid(row=0, column=3, padx=5, pady=5)

        ttk.Label(add_frame, text="Отчество:").grid(row=0, column=4, padx=5, pady=5)
        self.reader_patronymic = ttk.Entry(add_frame, width=20)
        self.reader_patronymic.grid(row=0, column=5, padx=5, pady=5)

        ttk.Label(add_frame, text="Телефон:").grid(row=0, column=6, padx=5, pady=5)
        self.reader_phone = ttk.Entry(add_frame, width=15)
        self.reader_phone.grid(row=0, column=7, padx=5, pady=5)

        ttk.Button(add_frame, text="➕ Добавить читателя", command=self.add_reader).grid(row=0, column=8, padx=10,
                                                                                        pady=5)

        # Таблица читателей
        columns = ('ID', 'Фамилия', 'Имя', 'Отчество', 'Телефон', 'Дата_регистрации')
        headings = ('№ билета', 'Фамилия', 'Имя', 'Отчество', 'Телефон', 'Дата регистрации')

        self.readers_table = TreeViewWithScroll(self.readers_tab, columns, headings, height=15)
        self.readers_table.pack(fill='both', expand=True, padx=10, pady=10)

    def setup_loans_tab(self):
        # Форма выдачи книги
        loan_frame = ttk.LabelFrame(self.loans_tab, text="Выдача книги")
        loan_frame.pack(fill='x', padx=10, pady=10)

        ttk.Label(loan_frame, text="Номер читательского билета:").grid(row=0, column=0, padx=5, pady=5)
        self.loan_reader_id = ttk.Entry(loan_frame, width=15)
        self.loan_reader_id.grid(row=0, column=1, padx=5, pady=5)

        ttk.Label(loan_frame, text="ISBN книги:").grid(row=0, column=2, padx=5, pady=5)
        self.loan_isbn = ttk.Entry(loan_frame, width=25)
        self.loan_isbn.grid(row=0, column=3, padx=5, pady=5)

        ttk.Button(loan_frame, text="📕 Выдать книгу", command=self.issue_book).grid(row=0, column=4, padx=10, pady=5)

        # Таблица выдач
        columns = ('ID', 'Читатель', 'Книга', 'Дата_выдачи', 'Статус')
        headings = ('ID', 'Читатель', 'Книга', 'Дата выдачи', 'Статус')

        self.loans_table = TreeViewWithScroll(self.loans_tab, columns, headings, height=15)
        self.loans_table.pack(fill='both', expand=True, padx=10, pady=10)

        # Кнопка возврата
        button_frame = ttk.Frame(self.loans_tab)
        button_frame.pack(fill='x', padx=10, pady=10)

        ttk.Button(button_frame, text="🔄 Отметить возврат", command=self.return_book).pack(side='left', padx=5)

    def load_books(self):
        """Загрузка всех книг"""
        query = """
            SELECT К.ISBN, К.Название, 
                   GROUP_CONCAT(А.Фамилия || ' ' || А.Имя, ', ') as Авторы,
                   Изд.Название as Издательство, К.Год_издания, К.Доступное_количество
            FROM Книга К
            JOIN Автор_книги АК ON К.ISBN = АК.ISBN
            JOIN Автор А ON АК.ID_Автора = А.ID_Автора
            JOIN Издательство Изд ON К.ID_Издательства = Изд.ID_Издательства
            GROUP BY К.ISBN
            ORDER BY К.Название
        """

        books = self.db.fetch_all(query)

        for item in self.books_table.tree.get_children():
            self.books_table.tree.delete(item)

        for book in books:
            self.books_table.tree.insert('', 'end', values=(
                book['ISBN'], book['Название'], book['Авторы'],
                book['Издательство'], book['Год_издания'], book['Доступное_количество']
            ))

    def load_readers(self):
        """Загрузка читателей"""
        readers = self.db.fetch_all("SELECT * FROM Читатель ORDER BY Номер_читательского_билета")

        for item in self.readers_table.tree.get_children():
            self.readers_table.tree.delete(item)

        for reader in readers:
            self.readers_table.tree.insert('', 'end', values=(
                reader['Номер_читательского_билета'], reader['Фамилия'],
                reader['Имя'], reader['Отчество'] or '', reader['Номер_телефона'],
                reader['Дата_регистрации']
            ))

    def load_loans(self):
        """Загрузка выдач"""
        query = """
            SELECT В.ID_Выдачи, 
                   Ч.Фамилия || ' ' || Ч.Имя as Читатель,
                   К.Название as Книга,
                   В.Дата_выдачи, В.Статус
            FROM Выдача_книг В
            JOIN Читатель Ч ON В.Номер_читательского_билета = Ч.Номер_читательского_билета
            JOIN Книга К ON В.ISBN = К.ISBN
            WHERE В.Статус = 'Выдана'
            ORDER BY В.Дата_выдачи DESC
        """

        loans = self.db.fetch_all(query)

        for item in self.loans_table.tree.get_children():
            self.loans_table.tree.delete(item)

        for loan in loans:
            self.loans_table.tree.insert('', 'end', values=(
                loan['ID_Выдачи'], loan['Читатель'], loan['Книга'],
                loan['Дата_выдачи'], loan['Статус']
            ))

    def add_book(self):
        """Добавление новой книги"""
        isbn = self.isbn_entry.get().strip()
        title = self.title_entry.get().strip()
        year = self.year_entry.get().strip()
        quantity = self.quantity_entry.get().strip()
        publisher_name = self.publisher_combo.get()
        author_name = self.author_combo.get()

        if not all([isbn, title, quantity, publisher_name, author_name]):
            show_message("Ошибка", "Заполните все поля!", "warning")
            return

        # Получаем ID издательства
        publisher = self.db.fetch_one("SELECT ID_Издательства FROM Издательство WHERE Название = ?", (publisher_name,))
        if not publisher:
            show_message("Ошибка", "Издательство не найдено!", "error")
            return

        # Получаем ID автора
        author = self.db.fetch_one("SELECT ID_Автора FROM Автор WHERE Фамилия || ' ' || Имя = ?", (author_name,))
        if not author:
            show_message("Ошибка", "Автор не найден!", "error")
            return

        # Добавляем книгу
        self.db.execute_query("""
            INSERT INTO Книга (ISBN, ID_Издательства, Название, Год_издания, Доступное_количество)
            VALUES (?, ?, ?, ?, ?)
        """, (isbn, publisher['ID_Издательства'], title, int(year) if year else None, int(quantity)))

        # Связываем с автором
        self.db.execute_query("INSERT INTO Автор_книги (ISBN, ID_Автора) VALUES (?, ?)", (isbn, author['ID_Автора']))

        show_message("Успех", "Книга добавлена!", "info")
        self.refresh()

    def add_reader(self):
        """Добавление нового читателя"""
        lastname = self.reader_lastname.get().strip()
        firstname = self.reader_firstname.get().strip()
        phone = self.reader_phone.get().strip()

        if not all([lastname, firstname, phone]):
            show_message("Ошибка", "Заполните обязательные поля!", "warning")
            return

        patronymic = self.reader_patronymic.get().strip()

        # Добавляем читателя
        reader_id = self.db.execute_query("""
            INSERT INTO Читатель (Фамилия, Имя, Отчество, Номер_телефона)
            VALUES (?, ?, ?, ?)
        """, (lastname, firstname, patronymic or None, phone))

        if reader_id:
            # Создаем пользователя для входа
            login = f"{lastname.lower()}{reader_id}"
            password = "reader123"

            self.db.execute_query("""
                INSERT INTO Пользователи (Логин, Пароль, Роль, ID_Читателя, Активен)
                VALUES (?, ?, 'Читатель', ?, 1)
            """, (login, password, reader_id))

            show_message("Успех", f"Читатель добавлен!\nЛогин: {login}\nПароль: {password}", "info")
            self.refresh()

    def issue_book(self):
        """Выдача книги"""
        reader_id = self.loan_reader_id.get().strip()
        isbn = self.loan_isbn.get().strip()

        if not all([reader_id, isbn]):
            show_message("Ошибка", "Заполните все поля!", "warning")
            return

        # Получаем ID сотрудника (текущего библиотекаря)
        staff = self.db.fetch_one("SELECT ID_Сотрудника FROM Персонал LIMIT 1")

        # Выдаем книгу
        result = self.db.execute_query("""
            INSERT INTO Выдача_книг (Номер_читательского_билета, ISBN, ID_Сотрудника, Статус)
            VALUES (?, ?, ?, 'Выдана')
        """, (int(reader_id), isbn, staff['ID_Сотрудника'] if staff else 1))

        if result:
            self.db.execute_query("UPDATE Книга SET Доступное_количество = Доступное_количество - 1 WHERE ISBN = ?",
                                  (isbn,))
            show_message("Успех", "Книга выдана!", "info")
            self.refresh()
        else:
            show_message("Ошибка", "Не удалось выдать книгу!", "error")

    def return_book(self):
        """Возврат книги"""
        selected = self.loans_table.tree.selection()
        if not selected:
            show_message("Ошибка", "Выберите выдачу!", "warning")
            return

        item = self.loans_table.tree.item(selected[0])
        loan_id = item['values'][0]

        if show_message("Подтверждение", "Отметить возврат книги?", "question"):
            self.db.execute_query("""
                UPDATE Выдача_книг SET Статус = 'Возвращена', Дата_возврата = DATE('now')
                WHERE ID_Выдачи = ?
            """, (loan_id,))

            self.db.execute_query("""
                UPDATE Книга SET Доступное_количество = Доступное_количество + 1
                WHERE ISBN = (SELECT ISBN FROM Выдача_книг WHERE ID_Выдачи = ?)
            """, (loan_id,))

            show_message("Успех", "Книга возвращена!", "info")
            self.refresh()

    def refresh(self):
        """Обновление данных"""
        self.load_books()
        self.load_readers()
        self.load_loans()