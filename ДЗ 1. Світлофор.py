color = input("Выедите цвет светофора (red, yellow, green): ").lower()

if color == "red":
    print("Стоп")
elif color == "yellow":
    print("Ожидать")
elif color == "green":
    print("Движение разрешено")
else:
    print("Неизвестный сигнал")


color = input("Введите цвет светофора (red, yellow, green): ").lower()

match color:
    case "red":
        print("Стоп")
    case "yellow":
        print("Ожидать")
    case "green":
        print("Движение разрешено")
    case _:
        print("Неизвестный сигнал")