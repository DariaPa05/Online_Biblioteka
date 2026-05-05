import tkinter as tk
from tkinter import ttk, messagebox
from database import Database
from utils import TreeViewWithScroll, show_message


class AdminWindow:
    def __init__(self, parent, username, user_id):
        self.parent = parent
        self.username = username
        self.user_id = user_id
        self.db = Database()
        self.db.connect()

        self.window = tk.Toplevel(parent)
        self.window.title(f"Онлайн-библиотека - Администратор: {username}")
        self.window.geometry("1200x700")
        self.window.state('zoomed')

        # Обработчик закрытия окна (крестик)
        self.window.protocol("WM_DELETE_WINDOW", self.on_closing)

        self.setup_ui()

        # Загружаем данные
        self.load_books()
        self.load_readers()
        self.load_staff()
        self.load_users()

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

        ttk.Label(top_frame, text=f"Администратор: {self.username}",
                  font=('Arial', 14, 'bold')).pack(side='left')

        ttk.Button(top_frame, text="Обновить", command=self.refresh).pack(side='right', padx=5)
        ttk.Button(top_frame, text="Выход", command=self.logout).pack(side='right', padx=5)

        # Создаем вкладки
        self.notebook = ttk.Notebook(self.window)
        self.notebook.pack(fill='both', expand=True, padx=10, pady=10)

        # Вкладка "Книги"
        self.books_tab = ttk.Frame(self.notebook)
        self.notebook.add(self.books_tab, text="📚 Управление книгами")
        self.setup_books_tab()

        # Вкладка "Читатели"
        self.readers_tab = ttk.Frame(self.notebook)
        self.notebook.add(self.readers_tab, text="👥 Управление читателями")
        self.setup_readers_tab()

        # Вкладка "Сотрудники"
        self.staff_tab = ttk.Frame(self.notebook)
        self.notebook.add(self.staff_tab, text="👔 Управление сотрудниками")
        self.setup_staff_tab()

        # Вкладка "Пользователи"
        self.users_tab = ttk.Frame(self.notebook)
        self.notebook.add(self.users_tab, text="🔐 Управление пользователями")
        self.setup_users_tab()

    def setup_books_tab(self):
        # Таблица книг
        columns = ('ISBN', 'Название', 'Авторы', 'Издательство', 'Год', 'Доступно')
        headings = ('ISBN', 'Название', 'Авторы', 'Издательство', 'Год', 'Доступно')

        self.books_table = TreeViewWithScroll(self.books_tab, columns, headings, height=15)
        self.books_table.pack(fill='both', expand=True, padx=10, pady=10)

        # Кнопки управления
        button_frame = ttk.Frame(self.books_tab)
        button_frame.pack(fill='x', padx=10, pady=10)

        ttk.Button(button_frame, text="➕ Добавить книгу", command=self.add_book_dialog).pack(side='left', padx=5)
        ttk.Button(button_frame, text="✏️ Редактировать книгу", command=self.edit_book_dialog).pack(side='left', padx=5)
        ttk.Button(button_frame, text="🗑️ Удалить книгу", command=self.delete_book).pack(side='left', padx=5)

    def setup_readers_tab(self):
        # Таблица читателей
        columns = ('ID', 'Фамилия', 'Имя', 'Отчество', 'Телефон', 'Дата_регистрации')
        headings = ('№ билета', 'Фамилия', 'Имя', 'Отчество', 'Телефон', 'Дата регистрации')

        self.readers_table = TreeViewWithScroll(self.readers_tab, columns, headings, height=15)
        self.readers_table.pack(fill='both', expand=True, padx=10, pady=10)

        # Кнопки управления
        button_frame = ttk.Frame(self.readers_tab)
        button_frame.pack(fill='x', padx=10, pady=10)

        ttk.Button(button_frame, text="✏️ Редактировать читателя", command=self.edit_reader_dialog).pack(side='left',
                                                                                                         padx=5)
        ttk.Button(button_frame, text="🗑️ Удалить читателя", command=self.delete_reader).pack(side='left', padx=5)

    def setup_staff_tab(self):
        # Форма добавления сотрудника
        add_frame = ttk.LabelFrame(self.staff_tab, text="Добавить сотрудника")
        add_frame.pack(fill='x', padx=10, pady=10)

        ttk.Label(add_frame, text="Фамилия:").grid(row=0, column=0, padx=5, pady=5)
        self.staff_lastname = ttk.Entry(add_frame, width=20)
        self.staff_lastname.grid(row=0, column=1, padx=5, pady=5)

        ttk.Label(add_frame, text="Имя:").grid(row=0, column=2, padx=5, pady=5)
        self.staff_firstname = ttk.Entry(add_frame, width=20)
        self.staff_firstname.grid(row=0, column=3, padx=5, pady=5)

        ttk.Label(add_frame, text="Отчество:").grid(row=0, column=4, padx=5, pady=5)
        self.staff_patronymic = ttk.Entry(add_frame, width=20)
        self.staff_patronymic.grid(row=0, column=5, padx=5, pady=5)

        ttk.Label(add_frame, text="Должность:").grid(row=0, column=6, padx=5, pady=5)
        self.staff_position = ttk.Combobox(add_frame, values=['Библиотекарь', 'Старший библиотекарь'], width=15)
        self.staff_position.grid(row=0, column=7, padx=5, pady=5)

        ttk.Label(add_frame, text="Телефон:").grid(row=0, column=8, padx=5, pady=5)
        self.staff_phone = ttk.Entry(add_frame, width=15)
        self.staff_phone.grid(row=0, column=9, padx=5, pady=5)

        ttk.Button(add_frame, text="➕ Добавить", command=self.add_staff).grid(row=0, column=10, padx=10, pady=5)

        # Таблица сотрудников
        columns = ('ID', 'Фамилия', 'Имя', 'Должность', 'Телефон', 'Дата_приема')
        headings = ('ID', 'Фамилия', 'Имя', 'Должность', 'Телефон', 'Дата приема')

        self.staff_table = TreeViewWithScroll(self.staff_tab, columns, headings, height=10)
        self.staff_table.pack(fill='both', expand=True, padx=10, pady=10)

        # Кнопки управления
        button_frame = ttk.Frame(self.staff_tab)
        button_frame.pack(fill='x', padx=10, pady=10)

        ttk.Button(button_frame, text="🗑️ Удалить сотрудника", command=self.delete_staff).pack(side='left', padx=5)

    def setup_users_tab(self):
        # Таблица пользователей
        columns = ('ID', 'Логин', 'Роль', 'Активен')
        headings = ('ID', 'Логин', 'Роль', 'Активен')

        self.users_table = TreeViewWithScroll(self.users_tab, columns, headings, height=15)
        self.users_table.pack(fill='both', expand=True, padx=10, pady=10)

        # Кнопки управления
        button_frame = ttk.Frame(self.users_tab)
        button_frame.pack(fill='x', padx=10, pady=10)

        ttk.Button(button_frame, text="🔒 Блокировать пользователя", command=self.toggle_user_status).pack(side='left',
                                                                                                          padx=5)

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

    def load_staff(self):
        """Загрузка сотрудников"""
        staff = self.db.fetch_all("SELECT * FROM Персонал ORDER BY ID_Сотрудника")

        for item in self.staff_table.tree.get_children():
            self.staff_table.tree.delete(item)

        for s in staff:
            self.staff_table.tree.insert('', 'end', values=(
                s['ID_Сотрудника'], s['Фамилия'], s['Имя'],
                s['Должность'] or '', s['Номер_телефона'], s['Дата_приема']
            ))

    def load_users(self):
        """Загрузка пользователей"""
        users = self.db.fetch_all("""
            SELECT ID_Пользователя, Логин, Роль, 
                   CASE WHEN Активен = 1 THEN 'Да' ELSE 'Нет' END as Активен
            FROM Пользователи
            ORDER BY ID_Пользователя
        """)

        for item in self.users_table.tree.get_children():
            self.users_table.tree.delete(item)

        for user in users:
            self.users_table.tree.insert('', 'end', values=(
                user['ID_Пользователя'], user['Логин'], user['Роль'], user['Активен']
            ))

    def add_book_dialog(self):
        """Диалог добавления книги"""
        dialog = tk.Toplevel(self.window)
        dialog.title("Добавить книгу")
        dialog.geometry("500x400")

        ttk.Label(dialog, text="ISBN:", font=('Arial', 10)).pack(pady=5)
        isbn_entry = ttk.Entry(dialog, width=40)
        isbn_entry.pack(pady=5)

        ttk.Label(dialog, text="Название:", font=('Arial', 10)).pack(pady=5)
        title_entry = ttk.Entry(dialog, width=40)
        title_entry.pack(pady=5)

        ttk.Label(dialog, text="Год издания:", font=('Arial', 10)).pack(pady=5)
        year_entry = ttk.Entry(dialog, width=40)
        year_entry.pack(pady=5)

        ttk.Label(dialog, text="Количество:", font=('Arial', 10)).pack(pady=5)
        quantity_entry = ttk.Entry(dialog, width=40)
        quantity_entry.insert(0, "1")
        quantity_entry.pack(pady=5)

        def save():
            isbn = isbn_entry.get().strip()
            title = title_entry.get().strip()
            year = year_entry.get().strip()
            quantity = quantity_entry.get().strip()

            if not all([isbn, title, quantity]):
                show_message("Ошибка", "Заполните ISBN, название и количество!", "warning")
                return

            # Используем первое издательство для простоты
            publisher = self.db.fetch_one("SELECT ID_Издательства FROM Издательство LIMIT 1")
            author = self.db.fetch_one("SELECT ID_Автора FROM Автор LIMIT 1")

            if publisher and author:
                self.db.execute_query("""
                    INSERT INTO Книга (ISBN, ID_Издательства, Название, Год_издания, Доступное_количество)
                    VALUES (?, ?, ?, ?, ?)
                """, (isbn, publisher['ID_Издательства'], title, int(year) if year else None, int(quantity)))

                self.db.execute_query("INSERT INTO Автор_книги (ISBN, ID_Автора) VALUES (?, ?)",
                                      (isbn, author['ID_Автора']))

                show_message("Успех", "Книга добавлена!", "info")
                dialog.destroy()
                self.load_books()
            else:
                show_message("Ошибка", "Нет издательств или авторов в БД!", "error")

        ttk.Button(dialog, text="Сохранить", command=save).pack(pady=20)

    def edit_book_dialog(self):
        """Диалог редактирования книги"""
        selected = self.books_table.tree.selection()
        if not selected:
            show_message("Ошибка", "Выберите книгу!", "warning")
            return

        item = self.books_table.tree.item(selected[0])
        isbn = item['values'][0]
        current_title = item['values'][1]
        current_year = item['values'][4]
        current_quantity = item['values'][5]

        dialog = tk.Toplevel(self.window)
        dialog.title("Редактировать книгу")
        dialog.geometry("400x300")

        ttk.Label(dialog, text="Название:", font=('Arial', 10)).pack(pady=5)
        title_entry = ttk.Entry(dialog, width=40)
        title_entry.insert(0, current_title)
        title_entry.pack(pady=5)

        ttk.Label(dialog, text="Год издания:", font=('Arial', 10)).pack(pady=5)
        year_entry = ttk.Entry(dialog, width=40)
        year_entry.insert(0, str(current_year) if current_year else "")
        year_entry.pack(pady=5)

        ttk.Label(dialog, text="Доступное количество:", font=('Arial', 10)).pack(pady=5)
        quantity_entry = ttk.Entry(dialog, width=40)
        quantity_entry.insert(0, str(current_quantity))
        quantity_entry.pack(pady=5)

        def save():
            title = title_entry.get().strip()
            year = year_entry.get().strip()
            quantity = quantity_entry.get().strip()

            if not title:
                show_message("Ошибка", "Название обязательно!", "warning")
                return

            self.db.execute_query("""
                UPDATE Книга 
                SET Название = ?, Год_издания = ?, Доступное_количество = ?
                WHERE ISBN = ?
            """, (title, int(year) if year else None, int(quantity), isbn))

            show_message("Успех", "Книга обновлена!", "info")
            dialog.destroy()
            self.load_books()

        ttk.Button(dialog, text="Сохранить", command=save).pack(pady=20)

    def delete_book(self):
        """Удаление книги"""
        selected = self.books_table.tree.selection()
        if not selected:
            show_message("Ошибка", "Выберите книгу!", "warning")
            return

        item = self.books_table.tree.item(selected[0])
        book_title = item['values'][1]

        if show_message("Подтверждение", f"Удалить книгу '{book_title}'?", "question"):
            self.db.execute_query("DELETE FROM Книга WHERE ISBN = ?", (item['values'][0],))
            show_message("Успех", "Книга удалена!", "info")
            self.load_books()

    def edit_reader_dialog(self):
        """Диалог редактирования читателя"""
        selected = self.readers_table.tree.selection()
        if not selected:
            show_message("Ошибка", "Выберите читателя!", "warning")
            return

        item = self.readers_table.tree.item(selected[0])
        reader_id = item['values'][0]

        dialog = tk.Toplevel(self.window)
        dialog.title("Редактировать читателя")
        dialog.geometry("400x350")

        ttk.Label(dialog, text="Фамилия:", font=('Arial', 10)).pack(pady=5)
        lastname_entry = ttk.Entry(dialog, width=40)
        lastname_entry.insert(0, item['values'][1])
        lastname_entry.pack(pady=5)

        ttk.Label(dialog, text="Имя:", font=('Arial', 10)).pack(pady=5)
        firstname_entry = ttk.Entry(dialog, width=40)
        firstname_entry.insert(0, item['values'][2])
        firstname_entry.pack(pady=5)

        ttk.Label(dialog, text="Отчество:", font=('Arial', 10)).pack(pady=5)
        patronymic_entry = ttk.Entry(dialog, width=40)
        patronymic_entry.insert(0, item['values'][3])
        patronymic_entry.pack(pady=5)

        ttk.Label(dialog, text="Телефон:", font=('Arial', 10)).pack(pady=5)
        phone_entry = ttk.Entry(dialog, width=40)
        phone_entry.insert(0, item['values'][4])
        phone_entry.pack(pady=5)

        def save():
            self.db.execute_query("""
                UPDATE Читатель 
                SET Фамилия = ?, Имя = ?, Отчество = ?, Номер_телефона = ?
                WHERE Номер_читательского_билета = ?
            """, (lastname_entry.get(), firstname_entry.get(),
                  patronymic_entry.get() or None, phone_entry.get(), reader_id))

            show_message("Успех", "Данные читателя обновлены!", "info")
            dialog.destroy()
            self.load_readers()

        ttk.Button(dialog, text="Сохранить", command=save).pack(pady=20)

    def delete_reader(self):
        """Удаление читателя"""
        selected = self.readers_table.tree.selection()
        if not selected:
            show_message("Ошибка", "Выберите читателя!", "warning")
            return

        item = self.readers_table.tree.item(selected[0])
        reader_name = f"{item['values'][1]} {item['values'][2]}"

        if show_message("Подтверждение", f"Удалить читателя '{reader_name}'?", "question"):
            self.db.execute_query("DELETE FROM Читатель WHERE Номер_читательского_билета = ?", (item['values'][0],))
            show_message("Успех", "Читатель удален!", "info")
            self.load_readers()

    def add_staff(self):
        """Добавление сотрудника"""
        lastname = self.staff_lastname.get().strip()
        firstname = self.staff_firstname.get().strip()
        position = self.staff_position.get()
        phone = self.staff_phone.get().strip()

        if not all([lastname, firstname, phone]):
            show_message("Ошибка", "Заполните обязательные поля!", "warning")
            return

        patronymic = self.staff_patronymic.get().strip()

        staff_id = self.db.execute_query("""
            INSERT INTO Персонал (Фамилия, Имя, Отчество, Должность, Номер_телефона)
            VALUES (?, ?, ?, ?, ?)
        """, (lastname, firstname, patronymic or None, position, phone))

        if staff_id:
            # Создаем пользователя для входа
            login = f"{lastname.lower()}{staff_id}"
            password = "lib123"

            self.db.execute_query("""
                INSERT INTO Пользователи (Логин, Пароль, Роль, ID_Сотрудника, Активен)
                VALUES (?, ?, 'Библиотекарь', ?, 1)
            """, (login, password, staff_id))

            show_message("Успех", f"Сотрудник добавлен!\nЛогин: {login}\nПароль: {password}", "info")
            self.load_staff()
            self.load_users()

        # Очищаем поля
        self.staff_lastname.delete(0, tk.END)
        self.staff_firstname.delete(0, tk.END)
        self.staff_patronymic.delete(0, tk.END)
        self.staff_phone.delete(0, tk.END)

    def delete_staff(self):
        """Удаление сотрудника"""
        selected = self.staff_table.tree.selection()
        if not selected:
            show_message("Ошибка", "Выберите сотрудника!", "warning")
            return

        item = self.staff_table.tree.item(selected[0])
        staff_name = f"{item['values'][1]} {item['values'][2]}"

        if show_message("Подтверждение", f"Удалить сотрудника '{staff_name}'?", "question"):
            self.db.execute_query("DELETE FROM Персонал WHERE ID_Сотрудника = ?", (item['values'][0],))
            show_message("Успех", "Сотрудник удален!", "info")
            self.load_staff()
            self.load_users()

    def toggle_user_status(self):
        """Блокировка/разблокировка пользователя"""
        selected = self.users_table.tree.selection()
        if not selected:
            show_message("Ошибка", "Выберите пользователя!", "warning")
            return

        item = self.users_table.tree.item(selected[0])
        user_id = item['values'][0]
        current_status = item['values'][3]

        new_status = 0 if current_status == 'Да' else 1
        self.db.execute_query("UPDATE Пользователи SET Активен = ? WHERE ID_Пользователя = ?", (new_status, user_id))

        show_message("Успех", "Статус пользователя изменен!", "info")
        self.load_users()

    def refresh(self):
        """Обновление данных"""
        self.load_books()
        self.load_readers()
        self.load_staff()
        self.load_users()