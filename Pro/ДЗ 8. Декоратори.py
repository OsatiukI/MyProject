from abc import ABC, abstractmethod


class Payment(ABC):
    @abstractmethod
    def get_amount(self):
        pass

    @abstractmethod
    def get_description(self):
        pass

    @abstractmethod
    def process(self):
        pass


class BasicPayment(Payment):
    def __init__(self, amount):
        if not isinstance(amount, (int, float)) or isinstance(amount, bool) or amount < 0:
            raise ValueError("Сумма платежа должна быть неотрицательным числом.")
        self.amount = amount

    def get_amount(self):
        return self.amount

    def get_description(self):
        return "Базовый платеж"

    def process(self):
        print("Обработка базового платежа...")


class PaymentDecorator(Payment):
    def __init__(self, payment):
        self.payment = payment

    def get_amount(self):
        return self.payment.get_amount()

    def get_description(self):
        return self.payment.get_description()

    def process(self):
        return self.payment.process()


class CommissionDecorator(PaymentDecorator):
    def get_amount(self):
        return round(self.payment.get_amount() * 1.02, 2)

    def get_description(self):
        return self.payment.get_description() + " + комиссия 2%"


class TaxDecorator(PaymentDecorator):
    def get_amount(self):
        return round(self.payment.get_amount() * 1.05, 2)

    def get_description(self):
        return self.payment.get_description() + " + налог 5%"


class InsuranceDecorator(PaymentDecorator):
    def get_amount(self):
        return round(self.payment.get_amount() + 20, 2)

    def get_description(self):
        return self.payment.get_description() + " + страховка 20 грн"


class LoggingDecorator(PaymentDecorator):

    def process(self):
        print("Начало обработки платежа.")
        self.payment.process()
        print("Обработка платежа завершена.")


class NotificationDecorator(PaymentDecorator):
    def process(self):
        self.payment.process()
        print("Уведомление об оплате отправлено.")