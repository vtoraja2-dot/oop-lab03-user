class User:

    def __init__(self, username, email, password, age):
        self.username = username

        self._email = ""
        self.__password = ""
        self.__age = 0

        self.email = email
        self.password = password
        self.age = age


if __name__ == "__main__":
    print("Класс User создан")
    # Тест
    try:
        u = User("test_user", "test@example.com", "securePass1!", 25)
        print(f"Пользователь {u.username} создан.")
    except Exception as e:
        print(f"Ошибка: {e}")