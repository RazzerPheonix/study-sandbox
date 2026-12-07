def line(length,direction = "h",symbol = "*"  ):
    if direction == "h":
        print(symbol * length)
    elif direction == "v":
        for i in range(1, length + 1):
            print(symbol)
length = int(input("Введите длинну линии: "))
direction = input("Выберите направление(вертикально - v, горизонтально - h): ")
symbol = input("Выберите символ: ")
line(length, direction, symbol)