size = int(input("Введите ширину: "))
symbol = input("Введите символ: ")
filled = int(input("Введите 1 или 2 (1 пустой, 2 заполненый): "))

def sq(size,symbol,filled) :
    i = 0
    if filled == 1:
        while i < size:
            if i == 0 or i == size - 1: 
                print(symbol * size)
            else:
                print(symbol + " " * (size-2) + symbol)
            i += 1
    elif  filled == 2:
        while i < size:
            print(symbol * size)
            i += 1
    else:
         while i < size:
                if i == 0 or i == size - 1: 
                    print(symbol * size)
                else:
                    print(symbol + " " * (size-2) + symbol)
                i += 1
sq(size,symbol,filled) 