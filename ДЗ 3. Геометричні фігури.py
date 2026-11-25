try:
    h = int(input("Введите высоту: "))
    w = int(input("Введите ширину: "))

    if h <= 0 or w <= 0:
        print("Ошибка: высота и ширина должны быть больше 0!")

    else:
        print("\n1. Прямоугольник:")
        for i in range(h):
            print("*" * w)

        print("\n2. Прямоугольный треугольник:")
        for i in range(1, h + 1):
            print("*" * i)

        print("\n3. Перевернутый треугольник:")
        for i in range(h, 0, -1):
            print("*" * i)

        print("\n4. Квадрат с пустотой внутри:")

        if h < 3 or w < 3:
            print("Невозможно нарисовать квадрат с пустотой внутри.")
            print("Высота и ширина должны быть не меньше 3.")
        else:
            for i in range(h):
                if i == 0 or i == h - 1:
                    print("*" * w)
                else:
                    print("*" + " " * (w - 2) + "*")
except ValueError:
    print("Ошибка: необходимо вводить только целые числа!")