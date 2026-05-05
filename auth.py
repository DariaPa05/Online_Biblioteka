from database import Database


class AuthSystem:
    """Система авторизации"""

    def __init__(self):
        self.db = Database()
        self.current_user = None
        self.current_role = None
        self.current_user_id = None

    def login(self, login, password):
        """Авторизация пользователя"""
        self.db.connect()

        query = """
            SELECT ID_Пользователя, Логин, Роль, ID_Сотрудника, ID_Читателя, Активен
            FROM Пользователи 
            WHERE Логин = ? AND Пароль = ? AND Активен = 1
        """

        user = self.db.fetch_one(query, (login, password))

        if user:
            self.current_user = user['Логин']
            self.current_role = user['Роль']
            self.current_user_id = user['ID_Пользователя']

            # Получаем ID читателя или сотрудника
            if user['Роль'] == 'Читатель':
                user_id = user['ID_Читателя']
            else:
                user_id = user['ID_Сотрудника']

            self.db.close()
            return True, user['Роль'], user_id

        self.db.close()
        return False, None, None

    def logout(self):
        """Выход из системы"""
        if self.db.connection:
            self.db.close()
        self.current_user = None
        self.current_role = None
        self.current_user_id = None

    def get_current_user(self):
        return self.current_user

    def get_current_role(self):
        return self.current_role