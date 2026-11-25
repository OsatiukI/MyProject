from decimal import Decimal

try:
    amount = input("Введите сумму в евро: ")
    amount = Decimal(amount.replace(",", "."))

    if amount < 0:
        print("Ошибка: сумма не может быть отрицательной!")
    elif amount != amount.quantize(Decimal("0.01")):
        print("Ошибка: допускается не более двух знаков после запятой!")
    else:
        cents = int(amount * 100)
        banknotes = [50000, 20000, 10000, 5000, 2000, 1000, 500]
        coins = [200, 100, 50, 20, 10, 5, 2, 1]
        banknotes_count = 0
        coins_count = 0
        print("\nСостав суммы:")
        for value in banknotes:
            count = cents // value
            if count > 0:
                print(f"{count} x {value // 100} €")
                banknotes_count += count
                cents %= value
        for value in coins:
            count = cents // value
            if count > 0:
                print(f"{count} x {value / 100:.2f} €")
                coins_count += count
                cents %= value
        print("\nКоличество банкнот:", banknotes_count)
        print("Количество монет:", coins_count)
except ValueError:
    print("Ошибка: введите корректную сумму!")
