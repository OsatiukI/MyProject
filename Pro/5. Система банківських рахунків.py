class BankAccount:
    def __init__(self, owner, account_number, balance=0):
        if balance < 0:
            raise ValueError("Начальный баланс не может быть отрицательным!")
        self.owner = owner
        self.account_number = account_number
        self.__balance = balance

    def deposit(self, amount):
        if amount <= 0:
            print("Ошибка: сумма пополнения должна быть больше нуля!")
            return False
        self.__balance += amount
        print(f"Счет пополнен на {amount:.2f} евро.")
        return True

    def withdraw(self, amount):
        if amount <= 0:
            print("Ошибка: сумма снятия должна быть больше нуля!")
            return False
        if amount > self.__balance:
            print("Ошибка: недостаточно средств на счете!")
            return False
        self.__balance -= amount
        print(f"Снято {amount:.2f} евро.")
        return True

    def transfer(self, other_account, amount):
        if not isinstance(other_account, BankAccount):
            print("Ошибка: указан некорректный счет!")
            return False
        if other_account is self:
            print("Ошибка: нельзя перевести деньги на тот же счет!")
            return False
        if amount <= 0:
            print("Ошибка: сумма перевода должна быть больше нуля!")
            return False
        if amount > self.__balance:
            print("Ошибка: недостаточно собственных средств для перевода!")
            return False
        self.__balance -= amount
        other_account.deposit(amount)
        print(
            f"Переведено {amount:.2f} евро "
            f"на счет {other_account.account_number}."
        )
        return True

    def get_balance(self):
        return self.__balance

    def _set_balance(self, value):
        self.__balance = value

    def __str__(self):
        return (
            f"Владелец: {self.owner}\n"
            f"Номер счета: {self.account_number}\n"
            f"Баланс: {self.__balance:.2f} евро"
        )

    def __eq__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented
        return self.account_number == other.account_number

    def __lt__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented
        return self.__balance < other.__balance


class SavingsAccount(BankAccount):
    def __init__(self,owner,account_number,balance=0,interest_rate=0.05):
        super().__init__(owner, account_number, balance)
        if interest_rate < 0:
            raise ValueError("Процентная ставка не может быть отрицательной!")
        self.interest_rate = interest_rate

    def add_interest(self):
        interest = self.get_balance() * self.interest_rate
        if interest <= 0:
            print("Нет средств для начисления процентов.")
            return
        self.deposit(interest)
        print(f"Начислены проценты: {interest:.2f} евро.")


class BusinessAccount(BankAccount):
    def __init__(self,owner,account_number,balance=0,credit_limit=1000):
        super().__init__(owner, account_number, balance)
        if credit_limit < 0:
            raise ValueError("Кредитный лимит не может быть отрицательным!")
        self.credit_limit = credit_limit

    def make_payment(self, amount):
        if amount <= 0:
            print("Ошибка: сумма платежа должна быть больше нуля!")
            return False
        available_money = self.get_balance() + self.credit_limit
        if amount > available_money:
            print("Ошибка: превышен доступный кредитный лимит!")
            return False
        new_balance = self.get_balance() - amount
        self._set_balance(new_balance)
        print(f"Бизнес-платеж выполнен на {amount:.2f} евро.")
        return True