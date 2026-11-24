h = int(input("Введите высоту: "))
w = int(input("Введите ширину: "))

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
for i in range(h):
    if i == 0 or i == h - 1:
        print("*" * w)
    else:
        print("*" + " " * (w - 2) + "*")