class User:

    def __init__(self, username, email, password, age):
        self.username = username

        self._email = ""
        self.__password = ""
        self.__age = 0

        self.email = email
        self.password = password
        self.age = age


    @property
    def email(self):
        return self._email

    @property
    def password(self):
        return "*" * len(self.__password) if self.__password else ""

    @property
    def age(self):
        return self.__age

    @email.setter
    def email(self, value):
        if not isinstance(value, str) or "@" not in value:
            raise ValueError("Некорректный email. Должен содержать символ '@'.")
        self._email = value.lower().strip()

    @password.setter
    def password(self, value):
        if not isinstance(value, str) or len(value) < 6:
            raise ValueError("Пароль слишком короткий должно быть минимум 6 символов.")
        self.__password = value

    @age.setter
    def age(self, value):
        if not isinstance(value, int) or value <= 0 or value > 150:
            raise ValueError("Некорректный возраст должен быть от 1 до 150.")
        self.__age = value


if __name__ == "__main__":
    print("Класс создан!")
    try:
        u = User("test_user", "test@example.com", "securePass1!", 25)
        print(f"Пользователь {u.username} создан.")
        print(f"Email: {u.email}, Возраст: {u.age}")
        print(f"Пароль (скрыт): {u.password}")
    except Exception as e:
        print(f"Ошибка: {e}")