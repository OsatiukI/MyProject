class Registration:
    def __init__(self):
        self.username = input("Введите имя пользователя: ")
        self.email = input("Введите электронную почту: ")
        self.age = input("Введите возраст: ")
        self.password = input("Введите пароль: ")
        self.errors = []

    def check_username(self):
        if len(self.username) < 5:
            self.errors.append("Имя должно содержать не менее 5 символов.")
        if self.username and self.username[0].isdigit():
            self.errors.append("Имя не может начинаться с цифры.")
        if " " in self.username:
            self.errors.append("Имя не должно содержать пробелов.")

    def check_email(self):
        if self.email.count("@") != 1:
            self.errors.append("Электронная почта должна содержать ровно один символ @.")

    def check_age(self):
        if not self.age.isdigit():
            self.errors.append("Возраст должен состоять только из цифр.")
        elif int(self.age) < 16:
            self.errors.append("Возраст должен быть не меньше 16 лет.")

    def check_password(self):
        if len(self.password) < 8:
            self.errors.append("Пароль должен содержать не менее 8 символов.")
        if " " in self.password:
            self.errors.append("Пароль не должен содержать пробелов.")
        if self.password and len(set(self.password)) == 1:
            self.errors.append("Пароль не может состоять из одинаковых символов.")

    def validate(self):
        self.check_username()
        self.check_email()
        self.check_age()
        self.check_password()
        print("\n--- Результат проверки ---")
        if len(self.errors) == 0:
            print("Регистрационные данные корректны!")
        else:
            print("Регистрационные данные некорректны!")
            print("\nОбнаруженные ошибки:")
            for error in self.errors:
                print("-", error)

registration = Registration()
registration.validate()