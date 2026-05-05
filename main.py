import tkinter as tk
from tkinter import ttk, messagebox
from auth import AuthSystem
from reader_window import ReaderWindow
from librarian_window import LibrarianWindow
from admin_window import AdminWindow
from utils import center_window, show_message
import sys


class LoginWindow:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Онлайн-библиотека - Вход в систему")
        self.root.geometry("500x480")
        center_window(self.root, 500, 480)

        # Обработчик закрытия главного окна
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)

        self.auth = AuthSystem()
        self.setup_ui()

    def on_closing(self):
        """Завершение программы при закрытии окна"""
        self.root.quit()
        self.root.destroy()
        sys.exit(0)

    def setup_ui(self):
        # Заголовок
        title_frame = ttk.Frame(self.root)
        title_frame.pack(fill='x', padx=20, pady=20)

        ttk.Label(title_frame, text="📚 ОНЛАЙН-БИБЛИОТЕКА",
                  font=('Arial', 18, 'bold')).pack()
        ttk.Label(title_frame, text="Система учета книжного фонда",
                  font=('Arial', 10)).pack()

        # Форма входа
        login_frame = ttk.LabelFrame(self.root, text="Авторизация", padding=20)
        login_frame.pack(fill='both', expand=True, padx=20, pady=10)

        ttk.Label(login_frame, text="Логин:", font=('Arial', 11)).grid(row=0, column=0, sticky='w', pady=10)
        self.login_entry = ttk.Entry(login_frame, width=30, font=('Arial', 11))
        self.login_entry.grid(row=0, column=1, pady=10, padx=10)

        ttk.Label(login_frame, text="Пароль:", font=('Arial', 11)).grid(row=1, column=0, sticky='w', pady=10)
        self.password_entry = ttk.Entry(login_frame, width=30, font=('Arial', 11), show="*")
        self.password_entry.grid(row=1, column=1, pady=10, padx=10)

        # Кнопки
        button_frame = ttk.Frame(login_frame)
        button_frame.grid(row=2, column=0, columnspan=2, pady=20)

        ttk.Button(button_frame, text="Войти", command=self.login, width=12).pack(side='left', padx=5)
        ttk.Button(button_frame, text="Очистить", command=self.clear_fields, width=12).pack(side='left', padx=5)
        ttk.Button(button_frame, text="📝 Регистрация", command=self.open_registration, width=15).pack(side='left',
                                                                                                      padx=5)

        # Информация о тестовых пользователях
        info_frame = ttk.LabelFrame(self.root, text="Тестовые пользователи", padding=10)
        info_frame.pack(fill='x', padx=20, pady=10)

        info_text = """
        📌 Администратор: admin / admin123
        📌 Библиотекарь: librarian / lib123
        📌 Читатель: ivanov / reader123
        📌 Читатель: petrova / reader123
        """

        ttk.Label(info_frame, text=info_text, font=('Arial', 9), justify='left').pack()

        # Привязываем Enter
        self.login_entry.bind('<Return>', lambda e: self.password_entry.focus())
        self.password_entry.bind('<Return>', lambda e: self.login())

    def open_registration(self):
        """Открыть окно регистрации"""
        self.root.withdraw()  # Скрываем окно входа
        RegistrationWindow(self.root)

    def login(self):
        """Обработка входа"""
        login = self.login_entry.get().strip()
        password = self.password_entry.get().strip()

        if not login or not password:
            messagebox.showwarning("Ошибка", "Введите логин и пароль!")
            return

        success, role, user_id = self.auth.login(login, password)

        if success:
            self.root.withdraw()  # Скрываем окно входа

            if role == 'Администратор':
                AdminWindow(self.root, login, user_id)
            elif role == 'Библиотекарь':
                LibrarianWindow(self.root, login, user_id)
            elif role == 'Читатель':
                ReaderWindow(self.root, login, user_id)
            else:
                messagebox.showerror("Ошибка", f"Неизвестная роль: {role}")
                self.root.deiconify()
        else:
            messagebox.showerror("Ошибка", "Неверный логин или пароль!")

    def clear_fields(self):
        """Очистка полей"""
        self.login_entry.delete(0, tk.END)
        self.password_entry.delete(0, tk.END)
        self.login_entry.focus()

    def run(self):
        """Запуск приложения"""
        self.root.mainloop()


class RegistrationWindow:
    """Окно регистрации нового пользователя"""

    def __init__(self, parent):
        self.parent = parent
        self.auth = AuthSystem()

        self.window = tk.Toplevel(parent)
        self.window.title("Онлайн-библиотека - Регистрация")
        self.window.geometry("600x550")
        center_window(self.window, 600, 550)

        # Обработчик закрытия окна
        self.window.protocol("WM_DELETE_WINDOW", self.on_closing)

        self.setup_ui()

    def on_closing(self):
        """Закрытие окна регистрации - возврат к авторизации"""
        self.window.destroy()
        self.parent.deiconify()  # Показываем окно входа

    def setup_ui(self):
        # Заголовок
        title_frame = ttk.Frame(self.window)
        title_frame.pack(fill='x', padx=20, pady=20)

        ttk.Label(title_frame, text="📝 РЕГИСТРАЦИЯ НОВОГО ПОЛЬЗОВАТЕЛЯ",
                  font=('Arial', 14, 'bold')).pack()
        ttk.Label(title_frame, text="Заполните все поля для регистрации",
                  font=('Arial', 10)).pack()

        # Форма регистрации
        reg_frame = ttk.LabelFrame(self.window, text="Личные данные", padding=20)
        reg_frame.pack(fill='both', expand=True, padx=20, pady=10)

        # Фамилия
        ttk.Label(reg_frame, text="Фамилия:", font=('Arial', 10)).grid(row=0, column=0, sticky='w', pady=8, padx=5)
        self.lastname_entry = ttk.Entry(reg_frame, width=30, font=('Arial', 10))
        self.lastname_entry.grid(row=0, column=1, pady=8, padx=5)

        # Имя
        ttk.Label(reg_frame, text="Имя:", font=('Arial', 10)).grid(row=1, column=0, sticky='w', pady=8, padx=5)
        self.firstname_entry = ttk.Entry(reg_frame, width=30, font=('Arial', 10))
        self.firstname_entry.grid(row=1, column=1, pady=8, padx=5)

        # Отчество
        ttk.Label(reg_frame, text="Отчество:", font=('Arial', 10)).grid(row=2, column=0, sticky='w', pady=8, padx=5)
        self.patronymic_entry = ttk.Entry(reg_frame, width=30, font=('Arial', 10))
        self.patronymic_entry.grid(row=2, column=1, pady=8, padx=5)

        # Телефон
        ttk.Label(reg_frame, text="Номер телефона:", font=('Arial', 10)).grid(row=3, column=0, sticky='w', pady=8,
                                                                              padx=5)
        self.phone_entry = ttk.Entry(reg_frame, width=30, font=('Arial', 10))
        self.phone_entry.grid(row=3, column=1, pady=8, padx=5)
        ttk.Label(reg_frame, text="Пример: +7-912-345-67-89", font=('Arial', 8), foreground='gray').grid(row=4,
                                                                                                         column=1,
                                                                                                         sticky='w',
                                                                                                         padx=5)

        # Разделитель
        ttk.Separator(reg_frame, orient='horizontal').grid(row=5, column=0, columnspan=2, sticky='ew', pady=15)

        # Данные для входа
        ttk.Label(reg_frame, text="Данные для входа", font=('Arial', 10, 'bold')).grid(row=6, column=0, columnspan=2,
                                                                                       pady=5)

        # Логин
        ttk.Label(reg_frame, text="Логин:", font=('Arial', 10)).grid(row=7, column=0, sticky='w', pady=8, padx=5)
        self.login_entry = ttk.Entry(reg_frame, width=30, font=('Arial', 10))
        self.login_entry.grid(row=7, column=1, pady=8, padx=5)
        ttk.Label(reg_frame, text="Латинские буквы и цифры", font=('Arial', 8), foreground='gray').grid(row=8, column=1,
                                                                                                        sticky='w',
                                                                                                        padx=5)

        # Пароль
        ttk.Label(reg_frame, text="Пароль:", font=('Arial', 10)).grid(row=9, column=0, sticky='w', pady=8, padx=5)
        self.password_entry = ttk.Entry(reg_frame, width=30, font=('Arial', 10), show="*")
        self.password_entry.grid(row=9, column=1, pady=8, padx=5)

        # Подтверждение пароля
        ttk.Label(reg_frame, text="Подтверждение пароля:", font=('Arial', 10)).grid(row=10, column=0, sticky='w',
                                                                                    pady=8, padx=5)
        self.confirm_entry = ttk.Entry(reg_frame, width=30, font=('Arial', 10), show="*")
        self.confirm_entry.grid(row=10, column=1, pady=8, padx=5)

        # Кнопки
        button_frame = ttk.Frame(reg_frame)
        button_frame.grid(row=11, column=0, columnspan=2, pady=20)

        ttk.Button(button_frame, text="✅ Зарегистрироваться", command=self.register, width=20).pack(side='left', padx=5)
        ttk.Button(button_frame, text="◀ Вернуться к авторизации", command=self.on_closing, width=25).pack(side='left',
                                                                                                           padx=5)

    def register(self):
        """Обработка регистрации"""
        # Получаем данные
        lastname = self.lastname_entry.get().strip()
        firstname = self.firstname_entry.get().strip()
        phone = self.phone_entry.get().strip()
        login = self.login_entry.get().strip()
        password = self.password_entry.get().strip()
        confirm = self.confirm_entry.get().strip()
        patronymic = self.patronymic_entry.get().strip()

        # Проверка обязательных полей
        if not all([lastname, firstname, phone, login, password]):
            show_message("Ошибка", "Заполните все обязательные поля!", "warning")
            return

        # Проверка пароля
        if password != confirm:
            show_message("Ошибка", "Пароли не совпадают!", "warning")
            return

        # Проверка длины пароля
        if len(password) < 4:
            show_message("Ошибка", "Пароль должен содержать минимум 4 символа!", "warning")
            return

        # Проверка логина (только латиница и цифры)
        if not login.replace('_', '').isalnum():
            show_message("Ошибка", "Логин может содержать только латинские буквы, цифры и символ подчеркивания!",
                         "warning")
            return

        # Проверка телефона (минимальная)
        if len(phone) < 10:
            show_message("Ошибка", "Введите корректный номер телефона!", "warning")
            return

        # Подключаемся к БД
        self.auth.db.connect()

        # Проверяем, существует ли логин
        existing = self.auth.db.fetch_one("SELECT ID_Пользователя FROM Пользователи WHERE Логин = ?", (login,))
        if existing:
            show_message("Ошибка", "Пользователь с таким логином уже существует!", "error")
            self.auth.db.close()
            return

        # Добавляем читателя в таблицу Читатель
        reader_id = self.auth.db.execute_query("""
            INSERT INTO Читатель (Фамилия, Имя, Отчество, Номер_телефона)
            VALUES (?, ?, ?, ?)
        """, (lastname, firstname, patronymic if patronymic else None, phone))

        if reader_id:
            # Добавляем пользователя
            user_id = self.auth.db.execute_query("""
                INSERT INTO Пользователи (Логин, Пароль, Роль, ID_Читателя, Активен)
                VALUES (?, ?, 'Читатель', ?, 1)
            """, (login, password, reader_id))

            if user_id:
                show_message("Успех",
                             f"Регистрация прошла успешно!\n\n"
                             f"Ваш читательский билет №: {reader_id}\n"
                             f"Логин: {login}\n"
                             f"Пароль: {password}\n\n"
                             f"Сохраните эти данные для входа!",
                             "info")

                # Закрываем окно регистрации и показываем окно входа
                self.auth.db.close()
                self.window.destroy()
                self.parent.deiconify()
            else:
                show_message("Ошибка", "Не удалось создать пользователя!", "error")
                self.auth.db.close()
        else:
            show_message("Ошибка", "Не удалось добавить читателя!", "error")
            self.auth.db.close()


if __name__ == "__main__":
    app = LoginWindow()
    app.run()