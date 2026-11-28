class BankAccount:
    def __init__(self, owner, account_number, balance=0):
        self.owner = owner
        self.account_number = account_number
        self.__balance = balance

    def deposit(self, amount):
        if amount <= 0:
            print("Ошибка: сумма пополнения должна быть больше нуля!")
            return
        self.__balance += amount
        print(f"Счет пополнен на {amount} евро.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Ошибка: сумма снятия должна быть больше нуля!")
            return
        self.__balance -= amount
        print(f"Снято {amount} евро.")

    def transfer(self, other_account, amount):
        if other_account is self:
            print("Ошибка: нельзя перевести деньги на тот же счет!")
            return
        if amount <= 0:
            print("Ошибка: сумма перевода должна быть больше нуля!")
            return
        if amount > self.__balance:
            print("Ошибка: недостаточно средств для перевода!")
            return
        self.__balance -= amount
        other_account.deposit(amount)
        print(f"Переведено {amount} евро на счет {other_account.account_number}.")

    def get_balance(self):
        return self.__balance

    def __str__(self):
        return (
            f"Владелец: {self.owner}\n"
            f"Номер счета: {self.account_number}\n"
            f"Баланс: {self.__balance} евро"
        )

    def __eq__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented
        return self.account_number == other.account_number

    def __lt__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented
        return self.get_balance() < other.get_balance()


class SavingsAccount(BankAccount):
    def __init__(self, owner, account_number, balance=0, interest_rate=0.05):
        super().__init__(owner, account_number, balance)
        self.interest_rate = interest_rate

    def add_interest(self):
        interest = self.get_balance() * self.interest_rate
        self.deposit(interest)
        print(f"Начислены проценты: {interest:.2f} евро.")


class BusinessAccount(BankAccount):
    def __init__(self, owner, account_number, balance=0, credit_limit=1000):
        super().__init__(owner, account_number, balance)
        self.credit_limit = credit_limit

    def withdraw(self, amount):
        if amount <= 0:
            print("Ошибка: сумма снятия должна быть больше нуля!")
            return
        available_money = self.get_balance() + self.credit_limit
        if amount > available_money:
            print("Ошибка: превышен кредитный лимит!")
            return
        current_balance = self.get_balance()
        new_balance = current_balance - amount
        if amount <= current_balance:
            super().withdraw(amount)
        else:
            super().withdraw(current_balance)
            self.deposit(0) if False else None
            self._set_balance(new_balance)

    def _set_balance(self, value):
        self._BankAccount__balance = value

    def make_payment(self, amount):
        print("Выполнение бизнес-платежа:")
        self.withdraw(amount)