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

    def check_password_strength(self):
        pwd = self.__password
        score = 0

        # Критерии оценки
        if len(pwd) >= 8: score += 1
        if any(c.isdigit() for c in pwd): score += 1
        if any(c.isupper() for c in pwd): score += 1
        if any(c in "!@#$%^&*()" for c in pwd): score += 1

        if score <= 1:
            return "Слабый"
        elif score == 2 or score == 3:
            return "Средний"
        else:
            return "Сильный"

    def display_info(self):
        print(f"\nПользователь: {self.username}")
        print(f"   Email: {self._email}")
        print(f"   Возраст: {self.__age}")
        print(f"   Пароль (скрыт): {self.password}")
        print(f"   Надежность пароля: {self.check_password_strength()}")

    def change_password(self, old_password, new_password):

        # Проверка старого пароля (сравниваем с приватным полем напрямую)
        if self.__password != old_password:
            raise PermissionError("Неверный старый пароль!")

        # Установка нового пароля через сеттер (автоматическая проверка длины >= 6)
        self.password = new_password
        print(f"Пароль пользователя '{self.username}' изменен.")

    def is_adult(self):
        return self.__age >= 18

    def get_status(self):
        if self.__age < 14:
            return "Ребёнок"
        elif self.__age < 18:
            return "Подросток"
        else:
            return "Взрослый"

if __name__ == "__main__":
    print("Тестирование")

    # Создание пользователя с сильным паролем
    u1 = User("ivan_dev", "ivan@example.com", "SecurePass1!", 25)
    u1.display_info()

    # Создание пользователя со слабым паролем
    u2 = User("borja_smith", "borja@test.org", "123456", 30)
    u2.display_info()

    # Проверка инвариантов (ошибки должны перехватываться)
    print("\nПроверка инвариантов")
    try:
        bad_user = User("test", "bad-email", "short", 20)
    except ValueError as e:
        print(f"Ошибка email: {e}")

    try:
        u1.age = -5
    except ValueError as e:
        print(f"Ошибка возраста: {e}")

    try:
        u1.password = "123"
    except ValueError as e:
        print(f"Ошибка пароля: {e}")

    print("\nТестирование смены пароля")
    try:
        u1.change_password("SecurePass1!", "NewStrongPass99!")
        print(f"Новая надежность: {u1.check_password_strength()}")
    except PermissionError as e:
        print(f"Ошибка: {e}")

    try:
        u1.change_password("WrongPassword", "SomePass")
    except PermissionError as e:
        print(f"Ошибка: {e}")