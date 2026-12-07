def odd_num(a, b):
    for i in range(a, b + 1):
        if i % 2 != 0:
            print(i)
a = int(input("Введите начало: "))
b = int(input("Введите конец: "))
odd_num(a, b)